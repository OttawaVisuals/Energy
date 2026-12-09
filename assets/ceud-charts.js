/*
 * ceud-charts.js — small hand-rolled SVG chart engine for the CEUD page.
 * No dependencies. Uses the shared #chart-tip element for tooltips.
 *
 * Charts are drawn at the container's real pixel width (viewBox = pixels), so text
 * stays crisp and hover positions match the data; they redraw when the container resizes.
 *
 *   CeudCharts.mount(container, {
 *     title, desc,                      // aria-label / description / export title
 *     x: {labels:[...], edge:true, every:n, rotate:true},
 *     left:  {min:0, max:null, format:fn, label:'PJ'},
 *     right: {min:0, max:null, format:fn, label:'index'},   // optional second axis
 *     layers: [                         // drawn in order
 *       {type:'area'|'bar'|'line'|'dot', stack:'key'|null, cluster:false,
 *        series:[{key,label,color,values:[...],axis:'left'|'right',dashed:false,fmt:fn}]}
 *     ],
 *     hatch: [bool,...],                // mark x positions as interpolated / assumed
 *     hatchNote: 'Hatched = interpolated',
 *     endLabels: true,                  // value label at the last point (ignored with a right axis)
 *     legend: true,                     // clickable legend (hide/show series)
 *     height: 280, width: null          // width defaults to the container's width
 *   });
 * Every chart gets CSV and PNG buttons. Nulls are gaps (lines break, bars skipped).
 * Nothing is interpolated here.
 *
 *   CeudCharts.exportPNG(svgElement, {title, legend:[{label,color}], filename})   // any SVG
 */
(function (root) {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var PAL = ['#378ADD', '#E8801A', '#1A7A55', '#B33A2E', '#533AB7', '#8A9BB0', '#0B2545', '#D6336C', '#0CA678', '#8C5A0E'];
  var FONT = 'Inter, system-ui, -apple-system, "Segoe UI", sans-serif';
  var INK = '#5C6E82', GRID = '#D2D8E3';
  var uid = 0;

  function injectCSS() {
    if (document.getElementById('ceud-charts-css')) return;
    var st = document.createElement('style');
    st.id = 'ceud-charts-css';
    st.textContent =
      '.chart-act{font:500 11px Inter,system-ui,sans-serif;text-transform:none;letter-spacing:0;color:#5C6E82;background:#fff;border:1px solid #D2D8E3;border-radius:6px;padding:3px 9px;cursor:pointer;line-height:1.4}' +
      '.chart-act:hover{color:#0B2545;border-color:#8A9BB0}.chart-act:focus-visible{outline:2px solid #E8A124;outline-offset:2px}' +
      '.chart-actions{display:inline-flex;gap:6px;flex:none}' +
      '.chart-tip .tip-dot{box-shadow:0 0 0 1px rgba(255,255,255,.9)}';
    document.head.appendChild(st);
  }

  function el(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function text(parent, x, y, anchor, str, extra) {
    var a = { x: x, y: y, 'text-anchor': anchor, 'font-family': FONT, 'font-size': 11, fill: INK };
    for (var k in extra) a[k] = extra[k];
    var t = el('text', a, parent);
    t.textContent = str;
    return t;
  }
  function fmtDefault(v) {
    if (v == null) return 'n/a';
    var a = Math.abs(v);
    return a >= 100 ? v.toFixed(0) : a >= 10 ? v.toFixed(1) : v.toFixed(2);
  }
  function niceScale(min, max, n) {
    if (max === min) max = min + 1;
    var span = max - min, step = Math.pow(10, Math.floor(Math.log10(span / n)));
    var err = (span / n) / step;
    step *= err >= 7.5 ? 10 : err >= 3.5 ? 5 : err >= 1.5 ? 2 : 1;
    var lo = Math.floor(min / step) * step, hi = Math.ceil(max / step) * step, t = [];
    for (var v = lo; v <= hi + step * 0.001; v += step) t.push(+v.toFixed(10));
    return { lo: lo, hi: hi, ticks: t };
  }
  function slug(s) { return String(s || 'chart').toLowerCase().replace(/[^a-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 60); }

  function extent(spec, axis, hidden) {
    var lo = Infinity, hi = -Infinity;
    spec.layers.forEach(function (L) {
      var stacks = {};
      L.series.forEach(function (s) {
        if ((s.axis || 'left') !== axis || hidden[s.key]) return;
        s.values.forEach(function (v, i) {
          if (v == null) return;
          if (L.stack) {
            var st = stacks[i] || (stacks[i] = { pos: 0, neg: 0 });
            if (v >= 0) st.pos += v; else st.neg += v;
            hi = Math.max(hi, st.pos); lo = Math.min(lo, st.neg, 0);
          } else { hi = Math.max(hi, v); lo = Math.min(lo, v); }
        });
      });
    });
    return [lo, hi];
  }

  /* ───────────────────────── drawing ───────────────────────── */
  function draw(svg, spec, hidden, tip) {
    var host = svg.parentNode;
    var W = spec.width || Math.round(host.clientWidth) || 640, H = spec.height || 280;
    var hasRight = spec.layers.some(function (L) { return L.series.some(function (s) { return s.axis === 'right'; }); });
    var hasAxisLabel = (spec.left && spec.left.label) || (spec.right && spec.right.label);
    var endLabels = spec.endLabels && !hasRight;
    var rot = !!spec.x.rotate;
    var endW = 44;
    if (endLabels) spec.layers.forEach(function (L) { L.series.forEach(function (s) {
      var lv = null; for (var k = s.values.length - 1; k >= 0; k--) { if (s.values[k] != null) { lv = s.values[k]; break; } }
      if (lv != null) endW = Math.max(endW, String((s.fmt || fmtDefault)(lv)).length * 6.4 + 12);
    }); });
    var ML = 50, MR = hasRight ? 50 : (endLabels ? Math.ceil(endW) : 16), MT = hasAxisLabel ? 26 : 12, MB = rot ? 50 : 30;
    var pw = W - ML - MR, ph = H - MT - MB;
    var labels = spec.x.labels, n = labels.length;
    var hasBar = spec.layers.some(function (L) { return L.type === 'bar'; });
    var edge = spec.x.edge != null ? spec.x.edge : !hasBar;
    function X(i) { return edge ? ML + pw * i / Math.max(1, n - 1) : ML + pw * (i + 0.5) / n; }
    var band = edge ? pw / Math.max(1, n - 1) : pw / n;

    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    svg.setAttribute('width', W);
    svg.setAttribute('height', H);
    svg.setAttribute('preserveAspectRatio', 'xMidYMid meet');
    svg.innerHTML = '';

    var scales = {};
    ['left', 'right'].forEach(function (ax) {
      var cfg = spec[ax] || {};
      var e = extent(spec, ax, hidden);
      if (e[0] === Infinity) e = [0, 1];
      var lo = cfg.min != null ? cfg.min : Math.min(0, e[0]);
      var hi = cfg.max != null ? cfg.max : e[1] * 1.05;
      var ns = niceScale(lo, hi, 4);
      if (cfg.min != null) ns.lo = cfg.min;
      if (cfg.max != null) ns.hi = cfg.max;
      scales[ax] = { lo: ns.lo, hi: ns.hi, cfg: cfg,
        ticks: ns.ticks.filter(function (t) { return t >= ns.lo - 1e-9 && t <= ns.hi + 1e-9; }),
        Y: function (v) { return MT + ph - (v - ns.lo) / (ns.hi - ns.lo) * ph; } };
    });

    var hid = 'ch-hatch-' + (++uid);
    var defs = el('defs', {}, svg);
    var pat = el('pattern', { id: hid, width: 5, height: 5, patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(45)' }, defs);
    el('line', { x1: 0, y1: 0, x2: 0, y2: 5, stroke: 'rgba(255,255,255,.6)', 'stroke-width': 2 }, pat);

    // if the given formatter makes neighbouring ticks identical (small ranges), add decimals
    function tickLabels(sc) {
      var f = sc.cfg.format || fmtDefault, l = sc.ticks.map(f);
      if (new Set(l).size === l.length) return l;
      for (var d = 1; d <= 3; d++) {
        var l2 = sc.ticks.map(function (t) { return t.toFixed(d); });
        if (new Set(l2).size === l2.length) return l2;
      }
      return l;
    }
    var L0 = scales.left, L0lab = tickLabels(L0);
    L0.ticks.forEach(function (t, ti) {
      var y = Math.round(L0.Y(t)) + 0.5;
      el('line', { x1: ML, x2: W - MR, y1: y, y2: y, stroke: GRID, 'stroke-width': 1 }, svg);
      text(svg, ML - 8, y + 4, 'end', L0lab[ti]);
    });
    if (L0.cfg.label) text(svg, 2, MT - 12, 'start', L0.cfg.label, { 'font-style': 'italic' });
    if (hasRight) {
      var R0 = scales.right;
      var R0lab = tickLabels(R0);
      R0.ticks.forEach(function (t, ti) { text(svg, W - MR + 8, R0.Y(t) + 4, 'start', R0lab[ti]); });
      if (R0.cfg.label) text(svg, W - 2, MT - 12, 'end', R0.cfg.label, { 'font-style': 'italic' });
    }
    var every = spec.x.every || Math.max(1, Math.ceil(n / Math.max(2, Math.floor(pw / 60))));
    labels.forEach(function (lb, i) {
      if (i % every !== 0 && i !== n - 1) return;
      if (i === n - 1 && i % every !== 0 && (n - 1 - (Math.floor((n - 1) / every) * every)) < every / 2) return; // avoid a cramped last label
      if (rot) text(svg, X(i) + 4, H - MB + 14, 'end', lb, { transform: 'rotate(-35 ' + (X(i) + 4) + ' ' + (H - MB + 14) + ')' });
      else text(svg, X(i), H - MB + 18, 'middle', lb);
    });
    if (L0.lo < 0) el('line', { x1: ML, x2: W - MR, y1: L0.Y(0), y2: L0.Y(0), stroke: INK, 'stroke-width': 1 }, svg);

    var ends = [];
    spec.layers.forEach(function (L) {
      var vis = L.series.filter(function (s) { return !hidden[s.key]; });
      var base = {};
      var nClu = L.cluster ? vis.length : 1;
      vis.forEach(function (s, si) {
        var sc = scales[s.axis || 'left'], Y = sc.Y, col = s.color;
        if (L.type === 'area') {
          var pts = [], bots = [];
          for (var i = 0; i < n; i++) {
            var v = s.values[i] == null ? 0 : s.values[i];
            var b = base[i] || 0; base[i] = b + v;
            pts.push([X(i), Y(b + v)]); bots.push([X(i), Y(b)]);
          }
          var d = 'M' + pts.map(function (p) { return p[0].toFixed(1) + ',' + p[1].toFixed(1); }).join('L') +
            'L' + bots.reverse().map(function (p) { return p[0].toFixed(1) + ',' + p[1].toFixed(1); }).join('L') + 'Z';
          el('path', { d: d, fill: col, 'fill-opacity': 0.88, stroke: '#fff', 'stroke-width': 0.6 }, svg);
          if (endLabels) ends.push({ y: Y(base[n - 1] - (s.values[n - 1] || 0) / 2), txt: (s.fmt || fmtDefault)(s.values[n - 1]), col: col });
        } else if (L.type === 'bar') {
          var bw = band * 0.72 / nClu;
          for (var j = 0; j < n; j++) {
            var vv = s.values[j]; if (vv == null) continue;
            var x0 = X(j) - band * 0.36 + (L.cluster ? si * bw : 0);
            var y0, y1;
            if (L.stack) {
              var st = base[j] || (base[j] = { pos: 0, neg: 0 });
              if (vv >= 0) { y0 = Y(st.pos); y1 = Y(st.pos + vv); st.pos += vv; } else { y0 = Y(st.neg); y1 = Y(st.neg + vv); st.neg += vv; }
            } else { y0 = Y(0); y1 = Y(vv); }
            el('rect', { x: x0.toFixed(1), y: Math.min(y0, y1).toFixed(1), width: (L.cluster ? bw : band * 0.72).toFixed(1), height: Math.max(0.5, Math.abs(y1 - y0)).toFixed(1), fill: col, 'fill-opacity': s.opacity || 0.92 }, svg);
          }
        } else if (L.type === 'line' || L.type === 'dot') {
          var dd = '', open = false;
          for (var k = 0; k < n; k++) {
            var w = s.values[k];
            if (w == null) { open = false; continue; }
            if (L.type === 'dot') { el('circle', { cx: X(k).toFixed(1), cy: Y(w).toFixed(1), r: s.r || 4.5, fill: col, stroke: '#fff', 'stroke-width': 1.75 }, svg); continue; }
            dd += (open ? 'L' : 'M') + X(k).toFixed(1) + ',' + Y(w).toFixed(1); open = true;
          }
          if (L.type === 'line') {
            // white halo keeps dark lines readable over dark areas
            var halo = el('path', { d: dd, fill: 'none', stroke: '#fff', 'stroke-opacity': 0.55, 'stroke-width': (s.width || 2) + 2.5, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, svg);
            var p = el('path', { d: dd, fill: 'none', stroke: col, 'stroke-width': s.width || 2, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, svg);
            if (s.dashed) { p.setAttribute('stroke-dasharray', '5,4'); halo.setAttribute('stroke-opacity', 0); }
            var last = s.values[n - 1];
            if (endLabels && last != null) ends.push({ y: Y(last), txt: (s.fmt || fmtDefault)(last), col: col });
          }
        }
      });
    });
    ends.sort(function (a, b) { return a.y - b.y; });
    for (var q = 1; q < ends.length; q++) if (ends[q].y - ends[q - 1].y < 13) ends[q].y = ends[q - 1].y + 13;
    ends.forEach(function (o) { text(svg, W - MR + 6, o.y + 4, 'start', o.txt, { fill: o.col, 'font-weight': 600 }); });

    if (spec.hatch) {
      spec.hatch.forEach(function (h, i) {
        if (!h) return;
        el('rect', { x: (X(i) - band / 2).toFixed(1), y: MT, width: band.toFixed(1), height: ph, fill: 'url(#' + hid + ')', 'pointer-events': 'none' }, svg);
      });
    }

    var hl = el('line', { x1: 0, x2: 0, y1: MT, y2: MT + ph, stroke: 'rgba(11,37,69,.45)', 'stroke-width': 1, 'stroke-dasharray': '3,3', 'data-export': 'skip', style: 'display:none;pointer-events:none' }, svg);
    var hit = el('rect', { x: ML, y: MT, width: pw, height: ph, fill: 'transparent', 'data-export': 'skip' }, svg);
    function move(evt) {
      var r = svg.getBoundingClientRect(), px = (evt.clientX - r.left) * (W / r.width);
      var i = edge ? Math.round((px - ML) / pw * (n - 1)) : Math.floor((px - ML) / pw * n);
      i = Math.max(0, Math.min(n - 1, i));
      hl.setAttribute('x1', X(i)); hl.setAttribute('x2', X(i)); hl.style.display = 'block';
      var rows = '';
      spec.layers.forEach(function (L) {
        L.series.forEach(function (s) {
          if (hidden[s.key]) return;
          rows += '<div class="tip-row"><span class="tip-dot" style="background:' + s.color + '"></span>' + s.label + ': ' +
            (s.values[i] == null ? 'n/a' : (s.fmt || (spec[s.axis || 'left'] || {}).format || fmtDefault)(s.values[i])) + '</div>';
        });
      });
      var note = spec.hatch && spec.hatch[i] ? '<div class="tip-row" style="opacity:.75">' + (spec.hatchNote || 'interpolated') + '</div>' : '';
      tip.innerHTML = '<strong>' + labels[i] + '</strong>' + rows + note;
      tip.style.display = 'block';
      var tw = tip.offsetWidth, th = tip.offsetHeight;
      var left = evt.clientX + 16, top = evt.clientY + 16;
      if (left + tw > window.innerWidth - 8) left = evt.clientX - tw - 16;
      if (top + th > window.innerHeight - 8) top = evt.clientY - th - 16;
      tip.style.left = Math.max(8, left) + 'px'; tip.style.top = Math.max(8, top) + 'px';
    }
    hit.addEventListener('mousemove', move);
    hit.addEventListener('click', move);
    hit.addEventListener('mouseleave', function () { tip.style.display = 'none'; hl.style.display = 'none'; });
  }

  /* ───────────────────────── export ───────────────────────── */
  function download(blobOrUrl, filename) {
    var url = typeof blobOrUrl === 'string' ? blobOrUrl : URL.createObjectURL(blobOrUrl);
    var a = document.createElement('a');
    a.href = url; a.download = filename;
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    if (typeof blobOrUrl !== 'string') setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }
  function csvCell(v) {
    v = v == null ? '' : String(v);
    return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v;
  }
  function exportCSV(spec, hidden) {
    var cols = [];
    spec.layers.forEach(function (L) {
      L.series.forEach(function (s) {
        if (hidden[s.key]) return;
        var unit = (spec[s.axis || 'left'] || {}).label;
        cols.push({ head: s.label + (unit ? ' [' + unit + ']' : ''), vals: s.values });
      });
    });
    var head = [spec.x.header || 'Year / category'].concat(cols.map(function (c) { return c.head; }));
    if (spec.hatch) head.push('Interpolated input');
    var lines = [head.map(csvCell).join(',')];
    spec.x.labels.forEach(function (lb, i) {
      var row = [lb].concat(cols.map(function (c) { var v = c.vals[i]; return v == null ? '' : +(+v).toFixed(4); }));
      if (spec.hatch) row.push(spec.hatch[i] ? 'yes' : 'no');
      lines.push(row.map(csvCell).join(','));
    });
    download(new Blob(['﻿' + lines.join('\r\n')], { type: 'text/csv;charset=utf-8;' }), 'ceud_' + slug(spec.title) + '.csv');
  }

  var STYLE_PROPS = ['fill', 'stroke', 'stroke-width', 'stroke-dasharray', 'stroke-linejoin', 'stroke-linecap',
    'opacity', 'fill-opacity', 'stroke-opacity', 'font-family', 'font-size', 'font-weight', 'font-style', 'text-anchor'];
  function inlineStyles(o, c) {
    if (o.nodeType !== 1) return;
    var cs = getComputedStyle(o);
    STYLE_PROPS.forEach(function (p) { c.style.setProperty(p, cs.getPropertyValue(p)); });
    for (var i = 0; i < o.children.length; i++) inlineStyles(o.children[i], c.children[i]);
  }
  function exportPNG(svg, opts) {
    opts = opts || {};
    var vb = svg.viewBox.baseVal;
    var W = vb && vb.width ? vb.width : svg.getBoundingClientRect().width;
    var H = vb && vb.height ? vb.height : svg.getBoundingClientRect().height;
    var clone = svg.cloneNode(true);
    inlineStyles(svg, clone);
    Array.prototype.slice.call(clone.querySelectorAll('[data-export="skip"]')).forEach(function (n) { n.parentNode.removeChild(n); });
    clone.setAttribute('xmlns', NS); clone.setAttribute('width', W); clone.setAttribute('height', H);
    var xml = new XMLSerializer().serializeToString(clone);
    var img = new Image();
    img.onload = function () {
      var scale = 2, pad = 18;
      var c = document.createElement('canvas');
      var ctx = c.getContext('2d');
      var fontL = '12px ' + FONT;
      var legend = opts.legend || [];
      ctx.font = fontL;
      var rows = [[]], x = 0;
      legend.forEach(function (it) {
        var w = ctx.measureText(it.label).width + 26;
        if (x + w > W && rows[rows.length - 1].length) { rows.push([]); x = 0; }
        rows[rows.length - 1].push({ it: it, x: x }); x += w;
      });
      var titleH = opts.title ? 30 : 0, legH = legend.length ? rows.length * 20 + 6 : 0, footH = 26;
      var CW = W + pad * 2, CH = pad + titleH + legH + H + footH + pad / 2;
      c.width = CW * scale; c.height = CH * scale;
      ctx.scale(scale, scale);
      ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, CW, CH);
      var y = pad;
      if (opts.title) { ctx.fillStyle = '#0B2545'; ctx.font = '600 15px ' + FONT; ctx.textBaseline = 'top'; ctx.fillText(opts.title, pad, y); y += titleH; }
      ctx.font = fontL; ctx.textBaseline = 'middle';
      rows.forEach(function (row, ri) {
        row.forEach(function (r) {
          ctx.fillStyle = r.it.color; ctx.fillRect(pad + r.x, y + ri * 20 + 5, 10, 10);
          ctx.fillStyle = INK; ctx.fillText(r.it.label, pad + r.x + 15, y + ri * 20 + 10);
        });
      });
      y += legH;
      ctx.drawImage(img, pad, y, W, H);
      ctx.fillStyle = '#8A9BB0'; ctx.font = '11px ' + FONT; ctx.textBaseline = 'top';
      ctx.fillText(opts.source || 'Source: NRCan Comprehensive Energy Use Database (2023 release) · ottawavisuals.github.io/Energy/ceud', pad, y + H + 8);
      c.toBlob(function (blob) { download(blob, (opts.filename || 'ceud_' + slug(opts.title)) + '.png'); }, 'image/png');
    };
    img.onerror = function () { alert('Could not render this chart as an image.'); };
    img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(xml);
  }
  function actionButtons(onCSV, onPNG) {
    injectCSS();
    var box = document.createElement('span');
    box.className = 'chart-actions';
    [['CSV', 'Download this chart’s data as CSV', onCSV], ['PNG', 'Download this chart as an image (PNG)', onPNG]].forEach(function (b) {
      if (!b[2]) return;
      var btn = document.createElement('button');
      btn.type = 'button'; btn.className = 'chart-act'; btn.textContent = b[0]; btn.title = b[1]; btn.setAttribute('aria-label', b[1]);
      btn.addEventListener('click', b[2]);
      box.appendChild(btn);
    });
    return box;
  }

  /* ───────────────────────── mount ───────────────────────── */
  function mount(container, spec) {
    injectCSS();
    var tip = document.getElementById('chart-tip');
    if (!tip) { tip = document.createElement('div'); tip.id = 'chart-tip'; tip.className = 'chart-tip'; document.body.appendChild(tip); }
    var ci = 0;
    spec.layers.forEach(function (L) {
      L.series.forEach(function (s) {
        if (!s.color) s.color = PAL[ci++ % PAL.length];
        if (!s.key) s.key = s.label;
      });
    });
    var hidden = {};
    container.innerHTML = '';
    var head = document.createElement('div');
    head.style.cssText = 'display:flex;justify-content:space-between;align-items:flex-start;gap:12px;margin-bottom:8px;flex-wrap:wrap';
    var legend = document.createElement('div');
    legend.className = 'chart-legend-inline';
    head.appendChild(legend);
    container.appendChild(head);
    var cw = document.createElement('div');
    cw.className = 'cw';
    cw.style.height = (spec.height || 280) + 'px';
    var svg = el('svg', { role: 'img', 'aria-label': (spec.title || '') + (spec.desc ? '. ' + spec.desc : '') });
    cw.appendChild(svg);
    container.appendChild(cw);
    if (spec.hatch && spec.hatchNote) {
      var note = document.createElement('div');
      note.className = 'note';
      note.textContent = spec.hatchNote;
      container.appendChild(note);
    }
    function legendItems() {
      var out = [];
      spec.layers.forEach(function (L) { L.series.forEach(function (s) { if (!hidden[s.key]) out.push({ label: s.label, color: s.color }); }); });
      return out;
    }
    head.appendChild(actionButtons(
      function () { exportCSV(spec, hidden); },
      function () { exportPNG(svg, { title: spec.title, legend: legendItems() }); }
    ));
    var curW = 0;
    function redraw() { draw(svg, spec, hidden, tip); curW = Math.round(cw.clientWidth); }
    if (spec.legend === false) legend.style.display = 'none';
    else {
      spec.layers.forEach(function (L) {
        L.series.forEach(function (s) {
          var it = document.createElement('span');
          it.className = 'chart-legend-item';
          it.tabIndex = 0;
          it.setAttribute('role', 'button');
          var ic = root.CeudCharts && root.CeudCharts.iconFor ? root.CeudCharts.iconFor(s.label, s.color) : '';
          it.innerHTML = (ic || '<span class="chart-legend-dot" style="background:' + s.color + (L.type === 'line' ? ';height:3px' : '') + '"></span>') + s.label;
          function toggle() { hidden[s.key] = !hidden[s.key]; it.classList.toggle('dim', !!hidden[s.key]); redraw(); }
          it.addEventListener('click', toggle);
          it.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); } });
          legend.appendChild(it);
        });
      });
    }
    redraw();
    if (typeof ResizeObserver !== 'undefined') {
      var t = null;
      new ResizeObserver(function () {
        if (Math.abs(Math.round(cw.clientWidth) - curW) < 2) return;
        clearTimeout(t); t = setTimeout(redraw, 60);
      }).observe(cw);
    }
    return { redraw: redraw, svg: svg };
  }

  root.CeudCharts = { mount: mount, exportPNG: exportPNG, actionButtons: actionButtons, download: download, PAL: PAL };
})(window);

/*
 * ceud-charts.js — small hand-rolled SVG chart engine for the CEUD page.
 * No dependencies. Reuses the page's CSS classes (.cw, .axis-line, .axis-text,
 * .hover-line, .chart-tip, .chart-legend-*) and the shared #chart-tip element.
 *
 * One spec draws one chart:
 *   CeudCharts.mount(container, {
 *     title, desc,                      // aria-label / description
 *     x: {labels:[...], edge:true},     // categories or years; edge = points run edge to edge
 *     left:  {min:0, max:null, format:fn, label:'PJ'},
 *     right: {min:0, max:null, format:fn, label:'index'},   // optional second axis
 *     layers: [                         // drawn in order
 *       {type:'area'|'bar'|'line'|'dot', stack:'key'|null, cluster:false,
 *        series:[{key,label,color,values:[...],axis:'left'|'right',dashed:false,fmt:fn}]}
 *     ],
 *     hatch: [bool,...],                // mark x positions as interpolated / assumed
 *     hatchNote: 'Hatched = interpolated',
 *     endLabels: true,                  // value label at the last point of each line/area series
 *     legend: true,                     // clickable legend (hide/show series)
 *     height: 280, width: 720
 *   });
 * Nulls are gaps (lines break, bars skipped). Nothing is interpolated here.
 */
(function (root) {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var PAL = ['#378ADD', '#E8A124', '#1A7A55', '#B33A2E', '#533AB7', '#8A9BB0', '#0B2545', '#D6336C', '#0CA678', '#C8881A'];

  function el(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function fmtDefault(v) {
    if (v == null) return 'n/a';
    var a = Math.abs(v);
    return a >= 100 ? v.toFixed(0) : a >= 10 ? v.toFixed(1) : v.toFixed(2);
  }
  // "nice" axis ticks
  function niceScale(min, max, n) {
    if (max === min) max = min + 1;
    var span = max - min, step = Math.pow(10, Math.floor(Math.log10(span / n)));
    var err = (span / n) / step;
    step *= err >= 7.5 ? 10 : err >= 3.5 ? 5 : err >= 1.5 ? 2 : 1;
    var lo = Math.floor(min / step) * step, hi = Math.ceil(max / step) * step, t = [];
    for (var v = lo; v <= hi + step * 0.001; v += step) t.push(+v.toFixed(10));
    return { lo: lo, hi: hi, ticks: t };
  }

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

  function draw(svg, spec, hidden, tip) {
    var W = spec.width || 720, H = spec.height || 280;
    var hasRight = spec.layers.some(function (L) { return L.series.some(function (s) { return s.axis === 'right'; }); });
    var hasAxisLabel = (spec.left && spec.left.label) || (spec.right && spec.right.label);
    var endLabels = spec.endLabels && !hasRight; // end labels would collide with the right-axis ticks
    var ML = 46, MR = hasRight ? 46 : (endLabels ? 38 : 14), MT = hasAxisLabel ? 24 : 12, MB = 28;
    var pw = W - ML - MR, ph = H - MT - MB;
    var labels = spec.x.labels, n = labels.length;
    var hasBar = spec.layers.some(function (L) { return L.type === 'bar'; });
    var edge = spec.x.edge != null ? spec.x.edge : !hasBar;
    function X(i) { return edge ? ML + pw * i / Math.max(1, n - 1) : ML + pw * (i + 0.5) / n; }
    var band = edge ? pw / Math.max(1, n - 1) : pw / n;

    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    svg.innerHTML = '';

    var scales = {};
    ['left', 'right'].forEach(function (ax) {
      var cfg = spec[ax] || {};
      var e = extent(spec, ax, hidden);
      if (e[0] === Infinity) { e = [0, 1]; }
      var lo = cfg.min != null ? cfg.min : Math.min(0, e[0]);
      var hi = cfg.max != null ? cfg.max : e[1] * 1.05;
      var ns = niceScale(lo, hi, 4);
      if (cfg.min != null) ns.lo = cfg.min;
      if (cfg.max != null) ns.hi = cfg.max;
      scales[ax] = { lo: ns.lo, hi: ns.hi, ticks: ns.ticks.filter(function (t) { return t >= ns.lo - 1e-9 && t <= ns.hi + 1e-9; }), cfg: cfg };
      scales[ax].Y = function (v) { return MT + ph - (v - ns.lo) / (ns.hi - ns.lo) * ph; };
    });

    // hatch pattern for interpolated / assumed positions
    var defs = el('defs', {}, svg);
    var pat = el('pattern', { id: 'ch-hatch', width: 5, height: 5, patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(45)' }, defs);
    el('rect', { width: 5, height: 5, fill: 'rgba(255,255,255,.0)' }, pat);
    el('line', { x1: 0, y1: 0, x2: 0, y2: 5, stroke: 'rgba(255,255,255,.55)', 'stroke-width': 2 }, pat);

    // gridlines + left axis
    var L0 = scales.left;
    L0.ticks.forEach(function (t) {
      var y = L0.Y(t);
      el('line', { x1: ML, x2: W - MR, y1: y, y2: y, 'class': 'axis-line' }, svg);
      el('text', { x: ML - 7, y: y + 3, 'text-anchor': 'end', 'class': 'axis-text' }, svg).textContent = (L0.cfg.format || fmtDefault)(t);
    });
    if (L0.cfg.label) el('text', { x: ML - 7, y: MT - 10, 'text-anchor': 'end', 'class': 'axis-text', 'font-style': 'italic' }, svg).textContent = L0.cfg.label;
    if (hasRight) {
      var R0 = scales.right;
      R0.ticks.forEach(function (t) {
        el('text', { x: W - MR + 7, y: R0.Y(t) + 3, 'text-anchor': 'start', 'class': 'axis-text' }, svg).textContent = (R0.cfg.format || fmtDefault)(t);
      });
      if (R0.cfg.label) el('text', { x: W - MR + 7, y: MT - 10, 'text-anchor': 'start', 'class': 'axis-text', 'font-style': 'italic' }, svg).textContent = R0.cfg.label;
    }
    // x labels
    var every = Math.max(1, Math.ceil(n / Math.max(2, Math.floor(pw / 56))));
    if (spec.x.every) every = spec.x.every;
    labels.forEach(function (lb, i) {
      if (i % every !== 0 && i !== n - 1) return;
      el('text', { x: X(i), y: H - MB + 16, 'text-anchor': 'middle', 'class': 'axis-text' }, svg).textContent = lb;
    });
    // zero line when axis goes negative
    if (L0.lo < 0) el('line', { x1: ML, x2: W - MR, y1: L0.Y(0), y2: L0.Y(0), stroke: 'var(--muted)', 'stroke-width': 1 }, svg);

    // layers
    var ends = [];
    spec.layers.forEach(function (L) {
      var vis = L.series.filter(function (s) { return !hidden[s.key]; });
      var base = {}; // stack base per index: pos/neg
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
          el('path', { d: d, fill: col, 'fill-opacity': 0.85, stroke: 'var(--white,#fff)', 'stroke-width': 0.5 }, svg);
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
            el('rect', { x: x0.toFixed(1), y: Math.min(y0, y1).toFixed(1), width: (L.cluster ? bw : band * 0.72).toFixed(1), height: Math.max(0.5, Math.abs(y1 - y0)).toFixed(1), fill: col, 'fill-opacity': s.opacity || 0.9 }, svg);
          }
        } else if (L.type === 'line' || L.type === 'dot') {
          var dd = '', open = false;
          for (var k = 0; k < n; k++) {
            var w = s.values[k];
            if (w == null) { open = false; continue; }
            if (L.type === 'dot') { el('circle', { cx: X(k).toFixed(1), cy: Y(w).toFixed(1), r: s.r || 4, fill: col, stroke: 'var(--white,#fff)', 'stroke-width': 1.5 }, svg); continue; }
            dd += (open ? 'L' : 'M') + X(k).toFixed(1) + ',' + Y(w).toFixed(1); open = true;
          }
          if (L.type === 'line') {
            var p = el('path', { d: dd, fill: 'none', stroke: col, 'stroke-width': s.width || 2, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, svg);
            if (s.dashed) p.setAttribute('stroke-dasharray', '4,3');
            var last = s.values[n - 1];
            if (endLabels && last != null) ends.push({ y: Y(last), txt: (s.fmt || fmtDefault)(last), col: col });
          }
        }
      });
    });
    // end labels, nudged apart
    ends.sort(function (a, b) { return a.y - b.y; });
    for (var q = 1; q < ends.length; q++) if (ends[q].y - ends[q - 1].y < 12) ends[q].y = ends[q - 1].y + 12;
    ends.forEach(function (o) { el('text', { x: W - MR + 5, y: o.y + 3, 'class': 'axis-text', fill: o.col, 'font-weight': 500 }, svg).textContent = o.txt; });

    // hatch overlay for interpolated / assumed positions
    if (spec.hatch) {
      spec.hatch.forEach(function (h, i) {
        if (!h) return;
        var w = band;
        el('rect', { x: (X(i) - w / 2).toFixed(1), y: MT, width: w.toFixed(1), height: ph, fill: 'url(#ch-hatch)', 'pointer-events': 'none' }, svg);
      });
    }

    // hover
    var hl = el('line', { 'class': 'hover-line', x1: 0, x2: 0, y1: MT, y2: MT + ph, style: 'display:none' }, svg);
    var hit = el('rect', { x: ML, y: MT, width: pw, height: ph, fill: 'transparent' }, svg);
    function move(evt) {
      var r = svg.getBoundingClientRect(), px = (evt.clientX - r.left) / r.width * W;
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
      tip.style.display = 'block'; tip.style.left = (evt.clientX + 14) + 'px'; tip.style.top = (evt.clientY + 14) + 'px';
    }
    hit.addEventListener('mousemove', move);
    hit.addEventListener('click', move);
    hit.addEventListener('mouseleave', function () { tip.style.display = 'none'; hl.style.display = 'none'; });
  }

  function mount(container, spec) {
    var tip = document.getElementById('chart-tip');
    if (!tip) { tip = document.createElement('div'); tip.id = 'chart-tip'; tip.className = 'chart-tip'; document.body.appendChild(tip); }
    // auto colours + keys
    var ci = 0;
    spec.layers.forEach(function (L) {
      L.series.forEach(function (s, i) {
        if (!s.color) s.color = PAL[ci++ % PAL.length];
        if (!s.key) s.key = s.label;
      });
    });
    var hidden = {};
    container.innerHTML = '';
    var legend = null;
    if (spec.legend !== false) {
      legend = document.createElement('div');
      legend.className = 'chart-legend-inline';
      legend.style.marginBottom = '8px';
      container.appendChild(legend);
    }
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
    function redraw() { draw(svg, spec, hidden, tip); }
    if (legend) {
      spec.layers.forEach(function (L) {
        L.series.forEach(function (s) {
          var it = document.createElement('span');
          it.className = 'chart-legend-item';
          it.tabIndex = 0;
          it.setAttribute('role', 'button');
          it.innerHTML = '<span class="chart-legend-dot" style="background:' + s.color + (L.type === 'line' ? ';height:3px' : '') + '"></span>' + s.label;
          function toggle() { hidden[s.key] = !hidden[s.key]; it.classList.toggle('dim', !!hidden[s.key]); redraw(); }
          it.addEventListener('click', toggle);
          it.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); } });
          legend.appendChild(it);
        });
      });
    }
    redraw();
    return { redraw: redraw, svg: svg };
  }

  root.CeudCharts = { mount: mount, PAL: PAL };
})(window);

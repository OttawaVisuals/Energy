# Energy Quiz

**Page:** [quiz.html](../quiz.html) · **Live:** https://ottawavisuals.github.io/Energy/quiz

Ten questions per round, built from the site's own data: guess, then see the real number.
Question styles are adapted from Atlas Play (a geography quiz in the SimpleViz repo).

## Pipeline

```
Python/build_quiz.py          # ceud_json/ + construction_json/ -> quiz_json/{meta,ceud,construction}.json
                              #   then runs the two scripts below
Python/build_quiz_shapes.py   # province outlines from geo_json/ -> quiz_json/shapes.json
Python/build_quiz_icons.py    # item icons -> quiz_json/icons.json; lists any item with no picture
Python/check_quiz.py          # checks every question; exits 1 on failure
Python/fetch_lucide_icons.py  # only when adding icons: copies Lucide SVGs to assets/vendor/lucide/
```

**Refresh:** run `build_quiz.py`, then `check_quiz.py`, after the CEUD or construction data
changes. `quiz_json/` is gitignored and published by `deploy.sh`. The question bank has 2,407
CEUD and 630 construction questions.

To add a topic, write `build_<topic>()` and add it to `TOPICS`. The page needs no change.

## Question styles

| Style | What the player does | Right when |
|---|---|---|
| Head to head (`compare`) | picks the larger of two | value is the larger |
| Put in order (`rank`) | places three cards on a podium | exact order |
| Find its place (`insert`) | slots one item into four ordered others | correct gap |
| Guess the gap (`gap`) | picks a ratio from four options | nearest option to the true ratio |
| Guess a share (`estimate`) | sets a slider, 0-100% | within ±15 / ±8 / ±3 points (easy / medium / hard) |
| Then vs now (`history`) | says which rose more, or fell less | larger % change |

## Topics

- **CEUD** (NRCan 2023 release, 2000-2023, *modelled*): home energy and direct GHG by region;
  national home energy by fuel, use and home type; commercial, industrial and transport;
  energy by sector; provincial gas, electricity and space-heating shares.
- **Construction** (CMHC via StatCan 34-10-0151, 2025 against 2000, *measured*): starts by
  province and home type; apartment and single-detached shares by province.

## Rules

- Every number is read from the source files. Each question uses one year, except Then vs now.
- Missing values are left out, not filled.
- Two items are compared only if they differ after rounding **and** by at least 3%
  (`|A−B| / max(|A|,|B|)`). Rejected pairs are counted in `quiz_json/meta.json`.
- Difficulty is a rule of thumb, not measured from players. Compare questions on wide-range
  measures use fixed cuts (gap up to 25% is hard, 65% and over is easy); shares use the tolerance; the rest use thirds of each bank.
- Rank and insert are capped at 60 questions per measure to keep the file small.
- Questions are drawn with a fixed seed, so the same data gives the same bank.
- Every question carries a *modelled* or *measured* badge.

## Limitations

- **What the data can't tell us:** anything about one building. GHG is direct (on-site) only,
  so provinces that heat with hydro power look near zero.
- **What we assumed:** a 3% gap is a real difference, and a smaller gap is harder. Neither is
  tested with players.
- **What would change the answer:** a new CEUD release, revised CMHC counts, or other cut-offs.
- Commercial, industrial and transport regions are NRCan's groupings (Atlantic; BC with the
  Territories). Construction has no territories, so provinces sum to slightly less than Canada.
- Outlines do not show relative size. Each is scaled to its own frame.
- Only the best score is stored, in the player's browser.

Icons: [Lucide](https://lucide.dev), ISC licence, copied into `assets/vendor/lucide/`.

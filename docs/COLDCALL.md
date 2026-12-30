# The Cold Call

**Page:** [coldcall.html](../coldcall.html) · **Live:** https://ottawavisuals.github.io/Energy/coldcall

A 30-minute online escape room for HVAC training. A rural house's propane furnace fails in
mid-winter and the player replaces it with a heat pump, solving six puzzles.

| Line | Step | Result |
|---|---|---|
| 1 | Furnace age (match it to its model sheet) | Made 1992 · 34 years old |
| 2 | Total heating need (rebuild a shredded propane statement) | 22,690 kWh of propane a year |
| 3 | Peak heating demand (blower door, thermal camera, seal the leaks) | 5.8 kW after air sealing |
| 4 | Managing the peak (schedule loads on Ontario ULO rates) | 13.0 kW peak |
| 5 | Energy and GHG savings (build the refrigerant loop) | 14,530 kWh and 3.8 t CO₂e a year |
| 6 | $ savings (balance yearly costs) | $1,885 a year |

Lines unlock in order. Lines 1, 3, 5 and 6 end with a teaching card that uses real data.
The cards never change puzzle answers.

**The house is fictional.** Building, performance and cost values in the puzzles are assumptions.

## Where the source lives

- **Edit here:** `C:\EscapeBackpack\Cold-Call\cold-call.html`.
- **This repo's copy:** `coldcall.html`, built by `Cold-Call\make-energy-copy.py`. Do not edit it by hand.
- A second copy with Escape Backpack branding is at `escapepack.ca/play/cold-call/`.
- **Teaching data:** `python Python/build_coldcall_teaching.py` writes `coldcall_json/teaching.json`
  and a copy beside the source. Publish it together with `coldcall.html`.

## Differences from the other tools

- The page has no simple and advanced methodology sections; each line's debrief explains it.
- The feedback button uses a Formspree form, which receives time, hints and wrong tries per line.
- The page is set to `noindex`.

## Puzzle assumptions

- Ontario Ultra-Low Overnight plan (OEB, from 2025-11-01): 3.9 / 15.7 / 39.1 ¢/kWh, less the
  23.5% Ontario Electricity Rebate, applied to the commodity price only.
- Propane: $0.75/L delivered (third-party guide, not an official price), 7.09 kWh/L, about 1.5 kg CO₂e/L.
- Ontario grid: about 70 g CO₂e/kWh.
- Furnace 78% AFUE; seasonal heat pump COP 2.8 (assumed); 10% less heat needed after sealing (assumed).
- Heating cost: `4,870 kWh × (0.50 × 0.039 + 0.40 × 0.157 + 0.10 × 0.391) × 0.765 = $452`. The
  time-of-use shares are assumed. Delivery, regulatory charges and taxes are left out.
- Yearly costs: $2,805 with propane and $920 with electricity, a difference of $1,885.

## Teaching cards: sources and method

| Card | Source | Method |
|---|---|---|
| Heating mix (line 1) | [NRCan CEUD, Canada residential Table 27](https://oee.nrcan.gc.ca/corporate/statistics/neud/dpa/showTable.cfm?type=CP&sector=res&juris=ca&year=2023&rn=27&page=0), 2000-2023 | Share of summed heating systems. 2023: 1,340,000 of 16,866,722 = 7.9% heat pumps. Counts primary systems only |
| Airtightness (line 3) | [NRCan EnerGuide open data](https://open.canada.ca/data/en/dataset/0a7619fd-2ffe-44b5-9027-3dfcec0866fd), 2025 file | Median ACH50 4.80 (quartiles 3.47 and 7.05), n = 16,888 |
| Equivalent opening (line 3) | same homes, `LEAKAR` (cm² at 10 Pa) | Median 1,190 cm², drawn as one circle 38.9 cm wide: `√(4 × area / π)` |
| Fuel emissions (line 5) | [ECCC emission factors](https://www.canada.ca/en/environment-climate-change/services/climate-change/pricing-pollution-how-it-will-work/output-based-pricing-system/federal-greenhouse-gas-offset-system/emission-factors-reference-values.html) v4.0, 2026; [GWP100](https://www.canada.ca/en/environment-climate-change/services/climate-change/greenhouse-gas-emissions/quantification-guidance/global-warming-potentials.html) 1/28/265 | `(CO₂ + 28 CH₄ + 265 N₂O) ÷ kWh per unit ÷ efficiency`. Electricity: grid factor ÷ COP (ON 59, QC 1.9, AB 438 g/kWh) |
| Cost of useful heat (line 6) | `prices_json/on.json` on 2026-12-30: [Hydro Ottawa](https://hydroottawa.com/en/accounts-services/accounts/rates-conditions), StatCan [25-10-0086](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510008601) and [18-10-0001](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000101) | `price ÷ kWh per unit ÷ efficiency` |

**Airtightness sample:** 230,609 records in the 2025 file → 107,260 first (D) audits → 22,167 in
Ontario → 17,485 single detached → 16,909 dated 2025 → 16,888 after keeping the earliest audit per
home. [CAN/CGSB-149.10-2019](https://publications.gc.ca/collections/collection_2019/ongc-cgsb/P29-149-010-2019-eng.pdf) is the test standard. No addresses or home IDs are published.

**Efficiencies:** gas 0.95, oil 0.85, propane 0.78, resistance 1.00, heat pump COP 2.8 (2, 3 and 4 can be picked).
**Energy content:** gas 10.3611 kWh/m³, oil 10.7778 kWh/L, propane 7.0917 kWh/L.
**Prices:** electricity 15.02 ¢/kWh (time-of-use with delivery, November 2026), gas $0.2964/m³ (Ontario average,
November 2025 to October 2026, less the monthly charge), oil $2.679/L (November 2026), propane $0.75/L (assumed). Players can
enter their own. To update the prices: `python Python/build_coldcall_teaching.py --prices-only`.

## Limitations

- **What the data can't tell us:** the airtightness sample is homes that had an audit, not all
  Ontario homes. The heating table can miss heat pumps used as a second system.
- **What we assumed:** every value listed under Puzzle assumptions.
- **What would change the answer:** the supplier, the winter, the real seasonal COP, and current prices.
- Equipment selection, defrost and backup heat are outside the game.
- Not tested on physical touch devices or with screen readers.

## Checks

```
node Python/check_coldcall.cjs              # puzzle rules, cost arithmetic, schedule
python Python/test_coldcall_teaching.py     # teaching data
```

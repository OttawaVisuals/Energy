# Questions for the NRCan EnerGuide / HOT2000 team

Open questions from building public tools on the
[EnerGuide Rating System open dataset](https://open.canada.ca/data/en/dataset/0a7619fd-2ffe-44b5-9027-3dfcec0866fd)
and HOT2000. Updated 2026-12-24.

**Who is asking.** We publish free, open-source tools on Canadian home energy, for homeowners and for
practitioners: Retrofit Explorer (1.54 million matched homes), New Homes Explorer and Heat Pump Explorer.
[Code and methods](https://github.com/OttawaVisuals/Energy).

**What we need.** Mostly confirmation. In several places we worked out what a field means from the data and would rather cite an
official answer. **Question 1 matters most.**

Advice already received from the EnerGuide data team is applied in [RETROFITS.md](RETROFITS.md): same-month audits
are usable, floor area should match within 5%, both audits should use the same weather file, and emissions should use current factors.

---

## 1. Monthly HOT2000 results

**Could the extract include these four monthly fields, or could they be shared another way?**

| Field (HTAP name) | Meaning |
|---|---|
| `energy_loadGJ` | monthly envelope loss |
| `solar_gainsGJ` | monthly usable solar gain |
| `internal_gainsGJ` | monthly usable internal gain |
| `aux_energy_GJ` | monthly heat still needed |

**Why.** The Heat Pump Explorer models 8,760 hours of heating load. CanmetENERGY's
[HTAP](https://github.com/canmet-energy/htap) builds hourly loads from these four fields. The public extract has only yearly
totals and `EGHDESHTLOSS`.

**What we do instead.** The user sets the design heat load and the outdoor temperature above which no heat is needed. The second
number stands in for all gains.

**Smallest useful answer:** the standard solar gain per city or weather station. It is the only term we cannot derive.

## 2. Design temperatures and weather files

`EGHDESHTLOSS` uses the design temperature of the home's weather station (`WEATHERLOC`, `WTHDATA`).

1. **Is there a published table of design temperature by station and library version?** We match stations to NBC Appendix C by
   name, which is exact for about 53% of homes. Our two largest, `TORONTO MET RES STN` and `TORONTO`, are both approximate and
   differ by 3.5 °C.
2. **Is it the 1% or the 2.5% January temperature?** Published values suggest 2.5%.
3. **Which NBC edition is behind each library?** `WTH100` covers 56.3% of our homes, `Wth2020` 35.4% and `Wth110` 8.0%. We use one
   edition for all and estimate a 2-3% error in peak load. Is that reasonable?

## 3. `EGHDESHTLOSS`

Is this right?

1. It is in watts, and is the heat loss at design conditions with **no credit** for sun or internal gains.
2. The main floor is at 21 °C. Is the basement at 21 °C or 19 °C?
3. Does it include ventilation, or only conduction and air leakage?
4. We assume no night setback.

## 4. Standard operating conditions

**Is there a published document that states these?** The HOT2000 User Guide v15.8, section 7.12, says only not to change them. We read
them from a CanmetENERGY `.h2k` file:

- 21 °C by day, 18 °C for 8 hours at night, 19 °C in the basement; 15% of internal gains go to the basement
- 2 adults and 1 child, home 50% of the time
- 18.6 kWh a day of indoor electricity (appliances 6.3, lighting 2.6, other 9.7)
- about 0.88 kW of usable internal gains in heating months

If not, could NRCan publish them as a short table?

## 5. Field meanings

**5.1 `EGHFURNACEAEC`.** We read it as energy used by the **main** heating system only. Is heat from a wood stove or basement baseboards left out?

**5.2 Heat pump fields**

- **`HPCAP`:** its median is 1.6 times the AHRI certificate over 318,585 rows, and 63% of repeated AHRI numbers carry different values.
  Is it a total for several units, or entry error?
- **`CCASHPCAP`:** matches certificates (median ratio 1.000) but only for cold-climate units since 2021. Is there an equivalent for other units?
- **`COP`:** it seems to be rated at 47 °F. For one common unit (AHRI 211644151) its median is 2.99, against 3.00 at 47 °F and 1.80 at
  5 °F in NEEP's table. Can you confirm?
- **`CCASHPCOP`, `CCASHPCAPACITYMAINTENANCE`:** both match certificates at 5 °F. Are they filled in from the AHRI number?
- **`FURNACETYPE`, `FURNACEFUEL`:** in homes with a heat pump they describe the backup. Is that intended?
- **`SUPPHTGTYPE1`, `SUPPHTGFUEL1`:** mostly wood stoves and fireplaces. Is this a third heating system, not the heat pump's backup?

**5.3 `ERSRating = 0`.** We read it as "not rated on the GJ scale", because 96.3% of these rows have an `EGHRating`. Is that right, and is there a list of
such codes?

**5.4 `ERSGHG`.** We no longer use this field. We would still like to cite which emission factors HOT2000 uses, and whether electricity
has one factor per province.

**5.5 `ESTARcchtPres` with a floor area of exactly 338 m².** 45,894 Ontario new-home evaluations share both. Nearly all date from
2005 to 2014. We read them as one reference house filed for the ENERGY STAR prescriptive path, and leave them out of floor area,
energy per m², emissions and insulation figures. **Is that right? If so, is the real floor area recorded, and do other packages work the same way?**

## 6. Matching audits

`EVALUATIONSID` links a D and an E audit of one project; `HOUSEID` is an address. We match **by address, oldest D to newest E**, to show
a home's full history across programs. This gives 1.54 million homes.

1. Would NRCan consider this a fair reading?
2. Is there a convention for homes audited many times?

## 7. NBC 9.36 tiers in Ontario and Quebec

Tier fields are almost empty there: **Ontario 0 of 70,568 homes, Quebec 1 of 2,577**. Alberta has 16,638 of 67,181 and BC 12,024 of 54,073.
**Is this because both provinces use their own energy codes?**

## 8. Smaller items

1. Is a hosted query service planned? Today the only access is about 8.3 GB of yearly CSV files.
2. Is the update schedule twice a year?
3. What are the terms for republishing summaries and small extracts of ERS data, and the NBC Appendix C values?

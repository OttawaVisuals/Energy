# Ottawa Geothermal Map

**Page:** `Geothermal/output/index.html` · **Live:** https://ottawavisuals.github.io/Energy/Geothermal/output/

Shows where ground-source heat pumps look promising in Ottawa: ground conductivity, drilling difficulty, groundwater,
grid capacity, sewers and zoning. **It is a first screening, not a design tool.**

The same folder holds a second pipeline that estimates heat demand for every Ottawa building (sections 3.10 to 3.13). Of its results,
only heat demand per map square is used on the map so far. The Ottawa Case Study will use the rest
([plan](../HEATDEMAND_PLAN.md)).

Script comments cite the section numbers below, so keep them.

## 1. Data sources

| Data | Source | Used for |
|---|---|---|
| Water wells | [Ontario Water Well Information System](https://www.ontario.ca/data/well-records), 2024 Q4 export | ground, water, difficulty |
| Bedrock map | Geological Survey of Canada national bedrock geology (`Wheeler_Bedrock`) | wells with no rock description |
| Conductivity values | VDI 4640 Part 1 (2010), as tabulated in Busby (2011), British Geological Survey. Checked against ASHRAE (Kavanaugh and Rafferty, 2014) and Banks (2012) | conductivity |
| Feeder capacity | [OEB Centralized Capacity Information Map](https://gis.planview.ca/portal/apps/experiencebuilder/experience/?id=81261dc17514429da65fbf52feca4c2e), Hydro Ottawa Limited, 3,423 areas, updated 2026-10-30 | grid layer |
| Zoning, sewers, open-loop potential | [City of Ottawa map services](https://maps.ottawa.ca/arcgis/rest/services) (Zoning/3, WastewaterInfrastructure/7 and 14, Planning/122) | siting |
| Building footprints, height, type | [Canada Structures](https://open.canada.ca/data/en/dataset/3829eee9-f898-4643-9ad8-f48575b8873d), Public Safety Canada; [NRCan LiDAR buildings](https://open.canada.ca/data/en/dataset/7a5cda52-c7df-427f-9ced-26f19a8a64d6) for missing heights | buildings |
| Dwelling types and ages | 2021 Census, dissemination areas (DAs) | buildings |
| Home energy use | EnerGuide audits; NRCan CEUD | heat demand |
| Large-building energy use | [Ontario EWRB](https://open.canada.ca/data/en/dataset/0eab2faf-6186-4a5b-8de1-b15872943c24), 2024 | heat demand |
| Heating fuel shares | Statistics Canada [38-10-0286](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3810028601), 2023 | heat demand |
| Weather, heat pump curves | [HeatPump/METHODOLOGY.md](../HeatPump/METHODOLOGY.md) | electrified load |

## 2. Pipeline

```bash
# Map
python Geothermal/scripts/combine_wells.py               # wells -> GeoPackage
python Geothermal/scripts/fetch_municipal_layers.py      # City of Ottawa layers
(cd GridCapacity && python Hydro.py)                     # writes to the current folder
python Geothermal/scripts/interpolate_conductivity.py
python Geothermal/scripts/build_difficulty.py
python Geothermal/scripts/build_suitability.py           # uses heat demand if it exists
python Geothermal/scripts/merge_layers.py
python Geothermal/scripts/build_map.py                   # -> output/index.html
python Geothermal/scripts/validate_against_city.py       # optional check

# Heat demand (run before build_suitability.py)
python Geothermal/scripts/fetch_zoning_full.py
python Geothermal/scripts/fetch_da_census.py
python Geothermal/scripts/build_building_stock.py
python Geothermal/scripts/build_building_demand.py
python Geothermal/scripts/build_electrified_load.py
python Geothermal/scripts/build_heat_demand.py
```

- **Packages:** `pandas numpy pyproj geopandas shapely scipy pyogrio rasterio requests`.
- `pyodbc` and the Access driver are needed only to export tables from the well database.
- **Refresh:** once a year is enough. Well records update every quarter.
- `Data/Raw/`, `Data/processed/` and `output/` are gitignored. The page is published on `gh-pages`.
- **To change the page**, edit `scripts/map_template.html`, not the output.

⚠️ **Two inputs were missing from the current build:**

- **Feeder capacity is zero in every suitability score.** `build_suitability.py` last ran before `ottawa_capacity.geojson` was in
  place. The feeder layer itself is correct. Run it again, then rebuild the map.
- **`Data/conductivity_reference.csv` is not on disk or in git.** The build used its fallback, which has the same defaults but no ranges or sources, so
  values in the assumptions panel cannot be changed. Recreate the file from the table in 3.7 before the next build.

## 3. Method

### 3.1 Wells (`combine_wells.py`)

Builds `ottawa_geothermal.gpkg`: 55,903 wells, 50,902 with a location.

- **Units:** everything becomes metres and L/min. A missing unit is read as feet.
- **Codes** are decoded with the seven tables in the well database. Unknown codes show as `code:NN`.
- **Missing values** are filled from other records where possible, and each well says where its value came from:

| Field | Main source | Fallback | Still missing |
|---|---|---|---|
| Location | shapefile | borehole coordinates (67 wells) | 5,001 |
| Bedrock depth | shapefile | shallowest logged rock layer (10,885) | 16,543 |
| Rock type | driller's log | GSC bedrock map (8,438) | 742 |

The first two bedrock sources differ by a median of 0.02 m where both exist. The GSC map is weaker evidence than a log.

**Lithology fallback from mapped geology**

| GSC rock type | Used as |
|---|---|
| paragneiss, metamorphic | gneiss |
| marble, sedimentary | limestone |
| granitoid, syenite, monzodiorite, intrusive | granite |

**Lithology buckets.** Each logged material goes into one of 14 groups, each with one conductivity (3.7). A well takes its thickest
bedrock layer, or its thickest known layer if there is no bedrock.

**Open-loop screen**

- **viable:** water level recorded and yield of at least 15 L/min
- **possible:** water level recorded, yield unknown
- **unlikely:** everything else, which mostly means missing data

#### 3.1b Well data quality

Says how complete a well's own log is, not how good the ground is. The map colours wells by it.

| Band | Rule | Mapped wells |
|---|---|---|
| good | bedrock depth recorded, every layer complete | 34,351 |
| medium | at least 50% of the depth has a complete layer | 7,652 |
| bad | everything else | 8,899 |

A layer is complete when it has a known material and a thickness. The 50% line is our choice. Bad wells still count in the
conductivity surface. `apply_well_quality.py` applies the rule to an existing GeoPackage.

### 3.2 City layers (`fetch_municipal_layers.py`)

- Industrial zoning means codes `IL, IG, IH, IP, RG, RH`.
- The City's service mislabels `IG` as transportation. By-law 2008-250 says General Industrial, which is what the map shows.
- The map shows trunk and combined sewers only.

### 3.3 Conductivity surface (`interpolate_conductivity.py`)

- 500 m squares; average of the 12 nearest wells, weighted by 1/distance².
- A square is drawn only if a well is within 2 km. **13,778 squares**, from 1.40 to 3.20 W/m·K.
- Confidence is high with 5 or more wells within 1.5 km (87% of squares).
- Low is below 2.0, medium 2.0 to 2.8, high above 2.8.

Each square stores the share of each material, so its value is `Σ share × conductivity`. The map can therefore recompute the
surface exactly when a value changes. The largest rounding error is 0.0034 W/m·K.

### 3.4 Merge (`merge_layers.py`)

Puts all layers in one file, tagged by `layer`. Shapes are simplified by about 10 m.

### 3.5 Map (`build_map.py`, `map_template.html`)

One self-contained Leaflet page of about 8 MB. Only the Leaflet library and the background map load from outside. Changing a conductivity value updates the surface, the
legend counts and the large-building score. Well colours do not change, because they show data quality.

### 3.6 Check against the City (`validate_against_city.py`)

Compares our wells with the City's open-loop rating (Planning/122).

- Average pump yield follows the City's order: **76 L/min in "High", 37 in "Average", 27 in "Low" and "None"**.
- 32,807 wells are outside the City's layer, which covers only the serviced area.
- The City does not publish how it made the rating.

### 3.7 Conductivity values and sources

W/m·K. Soils use saturated values, because most wells reach below the water table. Dry soil is far lower: sand drops from 2.4 to about 0.4.

| Material | Default | Range | Note |
|---|---|---|---|
| limestone | 2.8 | 2.5-4.0 | |
| dolostone | 3.0 | 2.8-4.3 | |
| sandstone | 2.3 | 1.3-5.1 | varies with quartz content |
| shale | 1.9 | 1.1-3.5 | |
| granite | 3.2 | 2.1-4.1 | |
| gneiss | 3.0 | 1.9-4.0 | differs by direction |
| clay | 1.4 | 0.9-2.3 | dry 0.4-1.0 |
| silt | 1.5 | 0.9-2.3 | dry as low as 0.4 |
| sand | 2.4 | 1.5-4.0 | dry 0.3-0.8 |
| gravel | 2.0 | 1.6-2.0 | dry about 0.4 |
| till | 1.8 | 1.1-2.9 | |
| fill | 1.5 | 0.5-2.0 | our estimate, no published category |
| basalt | 2.0 | 1.3-2.3 | |
| rock (type unknown) | 2.5 | 1.9-3.5 | our estimate, no published category |

### 3.8 Drilling difficulty (`build_difficulty.py`)

A score from 0 (easy) to 100 (hard) for a vertical borehole. **It ranks areas. It is not a quote.**

| Part | Points | Rule |
|---|---|---|
| Soil above bedrock | 40 | full at 30 m or more |
| Problem layers (boulders, stones, quicksand, hardpan) | 20 | 10 per layer |
| Rock hardness | 25 | granite and gneiss 1.0, basalt 0.7, unknown rock 0.5, limestone 0.4, sandstone 0.25, shale 0.15 |
| Flowing wells nearby | 15 | full when 10% of wells within 1 km flow |

- Easy is below 25, moderate 25 to 44, difficult 45 or more. Scores are rounded to 5. We chose the points and limits.
- Only the 35,702 wells with a known bedrock depth are scored.
- Result: 5,750 squares easy, 6,264 moderate, 1,389 difficult. Soil depth drives the east, hard rock the west.

### 3.9 Suitability (`build_suitability.py`)

Three scores from 0 to 100 per square, one for each type of project.

| Factor (0 to 1) | Rule | Homes and small commercial | Large buildings | District energy |
|---|---|---|---|---|
| Conductivity | (value − 1.2) ÷ 2.0 | 0.30 | 0.45 | |
| Easy drilling | 1 − difficulty ÷ 100 | 0.55 | 0.25 | |
| Open-loop wells nearby | viable share within 1.5 km ÷ 0.5 | 0.15 | | |
| Water yield nearby | 75th percentile ÷ 100 L/min | | | 0.20 |
| Feeder capacity | MVA ÷ 5 | | 0.20 | 0.15 |
| Employment zoning | yes or no | | 0.10 | 0.10 |
| Trunk sewer nearby | 1 − distance ÷ 1,000 m | | | 0.20 |
| Heat demand | from 3.13 | | | 0.35 |

- **Why these weights:** a house needs few boreholes, so drilling matters most. A large borefield's length depends on conductivity. District energy needs
  dense demand and a large heat source. They are our judgement, not fitted to real costs.
- **Current results** (median, range): homes 76 (34-90), large buildings 52 (19-72), district energy 15 (0-84). The last two are too low
  where feeders have room, because the feeder factor is zero in this build (section 2).

### 3.10 Building stock (`build_building_stock.py`)

One row per building: 414,111 buildings over 40 m² in the study area, **336,365 inside the City of Ottawa** (`in_ottawa_cd`).
**Use only the city rows for city totals.**

1. **Height:** Canada Structures (84.1%), NRCan LiDAR within 15 m (1.4%), or a default by type (14.5%).
   Storeys = height ÷ 3 m.
2. **Type:** the OpenStreetMap tag; then height for apartments (15 m or more is high-rise, 9 to 15 m low-rise); then zoning; then a weighted random draw from the area's census dwelling mix.
3. **Age:** a weighted random draw from the area's census mix.

- Draws use a fixed seed (`20260716`), so results repeat. They are meaningful for an area, **not for one address**.
- Default storeys: houses 2, low-rise 4, high-rise 10, commercial and industrial 1, institutional 2.

#### 3.10.1 Reconciliation with the census

- A high-rise needs a measured height.
- Modelled dwellings in a DA may exceed the census by at most 15%. Extra buildings become `accessory` (unheated), smallest first, and only
  those with no other evidence: 17,791 buildings.

Result: **429,282 modelled dwellings against 427,113 census households.** Detached homes are 23% high and row houses 27% low, because
many semis are drawn as separate houses. Together they are 3.4% high.

### 3.11 Heat demand per building (`build_building_demand.py`)

| Building | Method |
|---|---|
| Houses | EnerGuide model house of the same type and age, scaled by heated floor area (80% of gross; scale 0.5 to 2.5) |
| Apartments | 59.7 kWh/m²: the Ottawa row house, times CEUD's Ontario ratio of apartments to attached homes (0.789) |
| Commercial, institutional | median EWRB energy use × CEUD's heating share (57.4%): about 137 and 125 kWh/m² |
| Industrial | about 63 kWh/m². **Placeholder**, very low confidence |

- **Peak heat:** from the model house, or yearly heat ÷ full-load hours from Ottawa weather (1,143 to 1,592 hours).
- **Fuel:** EnerGuide shares by postal area, adjusted to Statistics Canada's Ottawa totals (gas 59%, electric 21%). No gas outside the
  serviced area. Each building then gets a random draw.
- EWRB gives no addresses, so it sets averages only.

**Checks, city only**

| Check | Result |
|---|---|
| Home heating | 6.68 TWh a year, 10% below CEUD scaled to Ottawa (7.38) |
| Average detached home | 22,655 kWh, 1% above CEUD |
| Heating emissions | 80% of the City's 2024 inventory for buildings |
| All buildings | 12.20 TWh a year |

### 3.12 Electrified load (`build_electrified_load.py`)

Converts every building heated with gas, oil, propane or wood, hour by hour over a typical Ottawa year. It uses the load model and curves of the Heat Pump Explorer and matches its engine.

- **Air-source heat pump:** the average installed unit, sized to the design heat loss. It stops at −15 °C.
- **Hybrid:** the old furnace takes over below −15 °C.
- **Ground-source:** COP 3.91 over the year and 3.55 at the design temperature.
- Large and non-residential buildings use a seasonal average (COP 2.15), with low confidence.

| City total, 253,271 buildings converted | Added electricity | Added peak at −22.8 °C |
|---|---|---|
| Air-source + electric backup | 4,613 GWh | 5,264 MW |
| Hybrid | 3,410 GWh | 0 MW (1,834 at its own worst hour) |
| Ground-source | 2,515 GWh | 1,482 MW |

- ⚠️ **The peaks are upper limits.** They assume every building peaks in the same hour. Homes already heated with electricity add up to 1,275 MW this
  way, close to Hydro Ottawa's whole peak of about 1,300 MW.
- **Compare the options with each other; do not quote the MW alone.**
- The average unit is off at −22.8 °C, so electric backup carries the full load. A unit that runs to −25 °C cuts the added peak to 2,836 MW.
- This is what would happen if every building converted, not a forecast.

### 3.13 Heat demand per square (`build_heat_demand.py`)

Adds up buildings inside the city per 500 m square. 6,722 of 13,778 squares have a building; the others are left out, not set to zero. Square totals equal building totals exactly.

- `build_suitability.py` uses `kwh_yr`.
- Totals per feeder, with a factor for buildings not peaking together, are not built yet.

## 4. Results

- **Conductivity:** 12,051 squares medium, 1,138 high (Shield rock in the west), 589 low (clay and silt).
- **Open-loop screen:** 31,775 wells viable, 3,602 possible, 15,469 unlikely.

## 5. Limitations

**What the data can't tell us**

1. **Conductivity is estimated from drillers' notes, not measured.** A real design needs a thermal test on site.
2. **"Unlikely" for open loop mostly means no data.**
3. **Ontario only.** Gatineau is blank.
4. **Few wells downtown.** Check the confidence flag there.
5. **Feeder capacity is a snapshot** for connection requests. It does not say how much new load a feeder can take.
6. **5,001 wells have no location** and are left off the map.

**What we assumed:** one conductivity per material, the points in the difficulty score, the weights in the suitability scores, and random draws for building type, age and
fuel.

**What would change the answer:** thermal tests, real drilling costs, building-level energy use, and measured feeder loads.

<p align="center">
  <img src="docs/icon.png" width="110" alt="India Flood AI icon">
</p>

<h1 align="center">India Flood AI</h1>

<p align="center">
  An open-source AI that estimates the <b>chance of a flood starting in the next 7 days for
  every one of India's 731 districts</b>, and says how sure it is.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/districts-731-1864ab" alt="731 districts">
  <img src="https://img.shields.io/badge/code-MIT-2f9e44" alt="Code: MIT">
  <img src="https://img.shields.io/badge/data-CC%20BY--NC%204.0-f08c00" alt="Data: CC BY-NC 4.0">
  <img src="https://img.shields.io/badge/website-Vercel-000000" alt="Hosted on Vercel">
</p>

<p align="center">
  <b>Live website:</b> <i>add your Vercel link here after deploying (see <a href="HOW_TO_PUBLISH.md">HOW_TO_PUBLISH.md</a>)</i>
</p>

<p align="center">
  <img src="docs/preview.png" width="950" alt="Flood-risk maps of India: this week, and a replay of 3-9 July 2023 with the real floods marked">
  <br><i>Left: this week's forecast. Right: a replay of 3-9 July 2023, a year the AI never saw.
  Blue dots are districts where a flood really started; the AI had flagged 93 of the 97 beforehand.</i>
</p>

> **A research and educational tool, not an official warning service.** Always follow the
> India Meteorological Department (IMD), the Central Water Commission (CWC) and your district
> administration.

## What it does

- **A risk map of India**, district by district: Low, Watch, Warning or Severe, for the next 7
  days.
- **How sure it is.** Every district gets a likely range and a High, Medium or Low confidence
  level. These come from running 31 versions of the weather forecast through 10 AI models.
- **Why.** The AI's top three reasons for each district, such as "heavy rain forecast upstream"
  or "soil already soaked".
- **Rain upstream, even outside India.** It follows each district's river upstream and watches
  the rain there. Assam floods when it pours in Tibet and Bhutan; Bihar floods when it pours in
  Nepal.
- **Replay a real flood week.** See what the AI predicted before the floods of July 2023.

## How it works

1. **It learns from history.** The AI learned from 12,700+ district floods recorded since 2000
   (India Flood Inventory, IIT Delhi and IMD) and the weather before each one. It uses 46
   inputs:
   - rain so far and the rain forecast
   - rain within 150 and 300 km, and upstream along the river
   - how soaked the soil is, and snow upstream
   - how unusual the rain is for that place
   - the landscape (height, slope, low land near rivers)
   - how often the district flooded before
2. **It predicts each week.** It downloads the latest NASA observations and the 7-day forecast,
   and scores every district.
3. **It says how sure it is.** 31 versions of the weather forecast (NOAA's GFS ensemble) x 10 AI
   models give 310 answers per district. Their spread gives the likely range and the confidence
   level. Missing or conflicting data, and rain beyond anything on record, lower the confidence.

The model is gradient-boosted decision trees (LightGBM). Each prediction is explained with SHAP
values.

## Does it work? Three honest tests

**1. Unseen years.** Every district and every week of 2022-2023, which the AI never saw:

| Method | ROC-AUC | PR-AUC | Floods caught | Alerts that were right |
|---|---|---|---|---|
| **AI (10 models, averaged)** | **0.888** | **0.198** | 58% | **11.4%** |
| Rule: heavy rain forecast | 0.859 | 0.129 | 65% | 7.3% |
| Rule: flood-prone district | 0.689 | 0.046 | 49% | 4.0% |

With the same number of alerts, the AI catches **14% more floods** than the rain rule. Random
guessing would be right 1.8% of the time.

**2. Real forecasts.** Seven big floods of 2024-2025 (Assam, Himachal, Tripura, Gujarat,
Vijayawada and Khammam, Bihar, Punjab), predicted using only the forecasts that existed
before them. Three days before each flood:

| | Flooded districts flagged | Other districts in those states flagged |
|---|---|---|
| AI, Watch or higher | **100%** | 90% |
| AI, Warning or higher | **84%** | 71% |
| Simple rain rule | 100% | 83% |

The main miss was Tripura, where about 80 mm was forecast and 370-580 mm fell. Each flood in the
test list links its source (`ai/data/manual/floods_2024_2025.csv`).

**3. Seen from space.** Sentinel-1 radar images of the Assam 2022, Bihar 2024 and Punjab 2025
floods confirm where the water was.

<p align="center">
  <img src="site/images/assam_2022.png" width="900" alt="Sentinel-1 radar images of the June 2022 Assam floods">
  <br><i>June 2022, Assam: new water in blue. The AI had Barpeta, Kamrup and Nalbari at Severe
  the week before.</i>
</p>

**What matters most** (sensitivity analysis): if the rain forecast is 20% off, 23% of risk
levels change. Wrong flood records change 12%, measured rain 6%, and upstream rain, soil
wetness and landscape data about 2% each. Better rain forecasts mean better warnings.

## Project layout

```
site/           the website that Vercel publishes (HTML page, map data, images)
ai/             the AI: data pipeline, trained models, tests, and a full interactive app
docs/           pictures for this README
vercel.json     tells Vercel to publish the site/ folder
```

- **Website:** `site/index.html` loads `site/data/districts.geojson` (every district's shape and
  forecast) and `site/data/meta.json` (dates and test results). It needs no build step.
- **AI:** see [ai/README.md](ai/README.md) to run it, retrain it, or update the website's
  forecast.

## Publish it yourself

[HOW_TO_PUBLISH.md](HOW_TO_PUBLISH.md) explains, step by step and without commands, how to put this
on GitHub and publish the website for free with Vercel.

## Limitations

- **Warnings are only as good as the rain forecast.** In the 2024-25 test, Tripura was missed
  because the forecast badly underestimated the rain.
- **Flood records are incomplete,** so some "false alarms" may be unrecorded floods.
- **District level only.** It can't say which village or street will flood, and radar images
  can't see flooded city streets.
- **The website shows the forecast from the date on the page.** It's updated by running the AI
  again (see [ai/README.md](ai/README.md)).

## Data and licences

- **Code:** MIT License ([LICENSE](LICENSE)).
- **Data and trained models:** each source keeps its own licence. The AI learned from the India
  Flood Inventory (CC BY-NC 4.0), so **the models and flood data are for non-commercial use**.
  District boundaries are under ODbL.
- Full credits and citations: **[DATA_LICENSES.md](DATA_LICENSES.md)**.

With thanks to the HydroSense Lab at IIT Delhi and IMD (India Flood Inventory), NASA POWER,
HydroSHEDS, Copernicus and ESA, WorldPop, geoBoundaries, Natural Earth, Open-Meteo, NOAA,
Microsoft Planetary Computer and OpenStreetMap.

## Contributing

Ideas, bug reports and improvements are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).

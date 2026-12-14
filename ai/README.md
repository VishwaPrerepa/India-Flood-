# The AI behind India Flood AI

This folder holds everything behind the website's forecast:
- the data pipeline,
- the 10 trained models,
- the checks,
- a full interactive app (Streamlit) with extra features: What if?, replay of any week,
  alerts in 12 languages, and a one-click forecast refresh.

You need Python 3.11 or newer.

## Set up

```bash
cd ai
python -m venv .venv
.venv/bin/pip install -r requirements.txt -r requirements-dev.txt   # Windows: .venv\Scripts\pip ...
.venv/bin/pytest -q                                                 # quick checks, no internet needed
```

## Run the full interactive app

```bash
.venv/bin/streamlit run app.py
```

It opens in your browser and adds things the website doesn't have: a What if? panel per district,
a replay of any week of 2022-2023, the 2024-25 test for every flood, alert messages in 12
languages, and a **Refresh the forecast now** button.

## Update the website

```bash
.venv/bin/python run_all.py --only 8    # this week's forecast (about 15-20 minutes)
.venv/bin/python run_all.py --only 11   # write it into ../site/data
```

Then upload the changed files in `site/data/` (and `docs/preview.png`) to GitHub. Vercel updates
the website by itself.

## The pipeline

`run_all.py` runs every step in order (about an hour the first time, mostly downloading).
`--from N` starts at step N, and `--only N` runs just step N.

| Step | Script | What it does |
|---|---|---|
| 1 | `src/01_districts.py` | 731 district outlines and states |
| 2 | `src/02_flood_history.py` | Past floods matched to districts (99% matched) |
| 3 | `src/03_weather.py` | Daily weather per district, 2000 to today (NASA POWER) |
| 4 | `src/04_river_basins.py` | Each district's river traced upstream, plus upstream weather |
| 5 | `src/05_land.py` | Landscape, rivers and population |
| 6 | `src/06_build_dataset.py` | Training table: 908,633 district-weeks, 46 inputs |
| 7 | `src/07_train.py` | Train 10 models, calibrate, test on 2022-2023, sensitivity analysis |
| 8 | `src/08_predict.py` | This week's forecast, with 31 weather versions, ranges and confidence |
| 9 | `src/09_real_forecast_test.py` | The 2024-25 test with archived real forecasts |
| 10 | `src/10_satellite_floods.py` | Sentinel-1 radar flood images |
| 11 | `src/11_export_website.py` | Export the results to the website (`../site`) |

Shared code:
- `src/features.py`: the 46 inputs, built the same way for training and live use
- `src/model.py`: averaging, calibration and explanations
- `src/uncertainty.py`: ranges, confidence and data checks
- `src/power.py`: NASA download
- `src/refresh.py`: the app's Refresh button
- `src/config.py`: settings and folders
- `alerts.py`: alert text in 12 languages

## What's included and what isn't

**Included:**
- the trained models (`models/`)
- the latest forecast and test results (`outputs/`)
- the district map and the small tables the app needs (`data/processed/`)
- the hand-checked 2024-25 flood list, with sources (`data/manual/`)

**Not included** because they're too big: the downloaded weather (`data/raw/`) and three large
tables (`weather.parquet`, `cell_weather.parquet`, `dataset.parquet`). Steps 3, 4 and 6 recreate
them, and you only need them to retrain the AI.

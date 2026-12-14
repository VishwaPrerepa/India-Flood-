"""
STEP 11: Export the AI's results to the website (the ../site folder that
Vercel publishes).

It writes:
  site/data/districts.geojson  every district's shape, this week's risk, how
                               sure the AI is, and a replay of a famous past
                               flood week (3-9 July 2023)
  site/data/meta.json          dates and test results shown on the page
  site/images/                 the charts and the satellite image
  docs/preview.png             the picture at the top of the README

Run it after refreshing the forecast (step 8):
    python src/11_export_website.py
Then upload the changed files to GitHub. Vercel updates the website by itself.
"""

import json
import shutil

import geopandas as gpd
import pandas as pd

import config
import model
import uncertainty

PROJECT = config.CODE_ROOT.parent             # the folder above ai/
SITE, DOCS = PROJECT / "site", PROJECT / "docs"
REPLAY_WEEK = "2023-07-03"                    # North India and Karnataka floods
IMAGES = {"satellite/assam_2022.png": "assam_2022.png",
          "07_reliability.png": "07_reliability.png",
          "07_sensitivity.png": "07_sensitivity.png"}


def main():
    (SITE / "data").mkdir(parents=True, exist_ok=True)
    (SITE / "images").mkdir(parents=True, exist_ok=True)
    info = json.loads((config.MODELS / "model_info.json").read_text())
    run = json.loads((config.OUTPUTS / "run_info.json").read_text())
    levels = info["alert_levels"]

    # ---- This week's forecast -------------------------------------------------
    live = pd.read_csv(config.OUTPUTS / "predictions_latest.csv")
    keep = ["district_id", "district", "state", "population", "chance", "chance_low", "chance_high",
            "risk_level", "confidence", "confidence_reason", "share_low", "share_watch",
            "share_warning", "share_severe", "rain_next_7d", "rain_p10", "rain_p90",
            "up_rain_next_7d", "reasons"]
    table = live[keep].copy()

    # ---- A replay of a famous flood week (the AI never saw 2023) ---------------
    replay = pd.read_parquet(config.OUTPUTS / "replay_2022_2023.parquet")
    week = replay[replay["date"] == pd.Timestamp(REPLAY_WEEK)].copy()
    week["r_level"] = uncertainty.level_of(week["probability"], levels)
    week["r_chance"] = model.calibrate(week["probability"], info)
    week["r_flood"] = week["flood_next_7d"].astype(int)
    table = table.merge(week[["district_id", "r_level", "r_chance", "r_flood"]],
                        on="district_id", how="left")

    for column in ["chance", "chance_low", "chance_high", "share_low", "share_watch",
                   "share_warning", "share_severe", "r_chance"]:
        table[column] = table[column].round(4)
    for column in ["rain_next_7d", "rain_p10", "rain_p90", "up_rain_next_7d"]:
        table[column] = table[column].round(0)
    table[["reasons", "confidence_reason"]] = table[["reasons", "confidence_reason"]].fillna("")

    shapes = gpd.read_file(config.PROCESSED / "districts.geojson")[["district_id", "geometry"]]
    shapes["geometry"] = shapes.geometry.simplify(0.02, preserve_topology=True)  # small and fast
    shapes = shapes.merge(table, on="district_id", how="left").drop(columns="district_id")
    shapes.to_file(SITE / "data" / "districts.geojson", driver="GeoJSON", COORDINATE_PRECISION=3)

    # ---- Numbers shown on the page -------------------------------------------
    test = pd.read_csv(config.OUTPUTS / "09_real_forecast_by_district.csv")
    three = test[test["lead_days"] == 3]
    flooded, others = three[three["flooded"]], three[~three["flooded"]]
    flooded_week = week[week["r_flood"] == 1]
    meta = {
        "forecast_for": live["forecast_for"].iloc[0],
        "updated": run["run_time"],
        "nasa_until": run["nasa_data_until"],
        "weather_versions": run.get("weather_versions", 0),
        "ai_models": run.get("ai_models", len(info["model_files"])),
        "test": info["test_results"],
        "same": info["same_alerts_comparison"],
        "real_test": {
            "floods": int(test["event"].nunique()), "districts": int(len(flooded)),
            "watch": round(100 * flooded["watch"].mean()),
            "warning": round(100 * flooded["warning"].mean()),
            "rule": round(100 * flooded["rule_alert"].mean()),
            "others_warning": round(100 * others["warning"].mean()),
            "others_rule": round(100 * others["rule_alert"].mean())},
        "replay": {
            "week": REPLAY_WEEK, "label": "3-9 July 2023",
            "floods": int(len(flooded_week)),
            "flagged": int((flooded_week["r_level"] != "Low").sum()),
            "warned": int(flooded_week["r_level"].isin(["Warning", "Severe"]).sum())},
    }
    (SITE / "data" / "meta.json").write_text(json.dumps(meta, indent=1))

    for source, name in IMAGES.items():
        shutil.copy(config.OUTPUTS / source, SITE / "images" / name)
    make_preview(shapes, meta)
    print(f"Website updated: forecast for {meta['forecast_for']}, {len(shapes)} districts. "
          f"Replay {meta['replay']['label']}: {meta['replay']['flagged']} of "
          f"{meta['replay']['floods']} real floods flagged.")


def make_preview(shapes, meta):
    """Two maps side by side for the README: this week, and the July 2023 replay."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.patches import Patch
    except ImportError:
        print("(matplotlib isn't installed, so the README picture wasn't updated)")
        return
    colours = {"Low": "#2f9e44", "Watch": "#f2c94c", "Warning": "#f08c00", "Severe": "#c92a2a"}
    fig, axes = plt.subplots(1, 2, figsize=(14, 7.6))
    for ax, column, title in ((axes[0], "risk_level", f"This week: {meta['forecast_for']}"),
                              (axes[1], "r_level", f"Replay: {meta['replay']['label']} (unseen year)")):
        shapes.plot(ax=ax, color=shapes[column].map(colours).fillna("#dee2e6"),
                    edgecolor="white", linewidth=0.15)
        ax.set_title(title, fontsize=13)
        ax.set_axis_off()
    floods = shapes[shapes["r_flood"] == 1].geometry.representative_point()
    axes[1].scatter(floods.x, floods.y, s=14, color="#1c3d8f", edgecolor="white", linewidth=0.6,
                    zorder=3, label="a flood really started")
    handles = [Patch(color=c, label=l) for l, c in colours.items()]
    handles.append(plt.Line2D([], [], marker="o", color="w", markerfacecolor="#1c3d8f",
                              markersize=7, label="a flood really started (replay)"))
    fig.legend(handles=handles, loc="lower center", ncol=5, frameon=False, fontsize=11)
    fig.suptitle("India Flood AI: chance of a flood starting in the next 7 days, every district",
                 fontsize=15)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.9, bottom=0.08, wspace=0.02)
    DOCS.mkdir(exist_ok=True)
    fig.savefig(DOCS / "preview.png", dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()

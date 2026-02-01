import streamlit as st
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import contextily as cx
from pathlib import Path

DATA_DIR = Path(__file__).parents[2] / "data"

survey_data = pd.read_csv(DATA_DIR / "SurveyData20260131.csv")

site_locs = gpd.read_file(DATA_DIR / "wheatbelt_sites_vera.gpkg")

site_locs = site_locs.rename(columns={"Site No": "Site_ID"})
site_locs_3857 = site_locs.to_crs(epsg=3857)
xmin, ymin, xmax, ymax = site_locs_3857.total_bounds + 2e4


common_names = sorted(survey_data["common_name"].unique())


def plot_species(
    common_name: str, ax: plt.Axes | None = None, show_legend: bool = True
) -> tuple[plt.Figure, plt.Axes]:
    if common_name not in common_names:
        raise KeyError(f"{common_name} not found in common_names")
    # Filter survey data
    df_species = survey_data[survey_data["common_name"] == common_name]

    # Join with site locations
    gdf = site_locs_3857.merge(
        df_species[["Site_ID", "Frequency"]],
        on="Site_ID",
        how="left",
    )

    if not ax:
        fig, ax = plt.subplots(figsize=(8, 8))
    else:
        fig = ax.get_figure()

    markersize = gdf["Frequency"].fillna(0) * 200 + 20

    gdf.plot(
        ax=ax,
        column="Frequency",
        cmap="viridis",
        legend=show_legend,
        vmin=0,
        vmax=1,
        markersize=markersize,
        edgecolor="k",
        alpha=0.8,
        missing_kwds={
            "color": "lightgrey",
            "label": "No data",
            "alpha": 0.5,
        },
    )

    # Fix extent BEFORE adding basemap
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)

    # Add basemap (cached tiles reused)
    cx.add_basemap(
        ax,
        source=cx.providers.CartoDB.Positron,
        attribution=False,
    )

    ax.set_title(f"Frequency: {common_name}")
    # ax.set_axis_off()
    return fig, ax


def frequency_form() -> None:
    option: str | None = st.selectbox(
        label="Select Common Name",
        options=common_names,
    )
    if option:
        fig, ax = plot_species(common_name=option)
        st.spinner()
        st.pyplot(fig)

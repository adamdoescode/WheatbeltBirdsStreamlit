import contextily as cx
import matplotlib.pyplot as plt
import streamlit as st

from utils.load_data import common_names, site_locs_3857, survey_data

xmin, ymin, xmax, ymax = site_locs_3857.total_bounds + 2e4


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
    if "option" not in st.session_state:
        st.session_state.option = "Australian Hobby"
    st.session_state["option"] = st.selectbox(
        label="Select Common Name",
        options=common_names,
    )

    st.spinner()
    fig, ax = plot_species(common_name=st.session_state["option"])
    st.pyplot(fig)

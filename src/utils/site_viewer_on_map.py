import streamlit as st
import pydeck as pdk

from utils.load_data import site_locs_3857


def site_viewer() -> None:
    _ = st.dataframe(site_locs_3857, on_select="rerun", selection_mode="single-row")

    layer = pdk.Layer(
        "ScatterplotLayer",
        data=site_locs_3857,
        get_position="[Longitude, Latitude]",
        get_radius=1000,
        pickable=True,
    )
    st.pydeck_chart(
        pdk.Deck(
            map_style=None,
            initial_view_state=pdk.ViewState(
                latitude=-31.63708112,
                longitude=117.59062889,
                zoom=7,
            ),
            layers=layer,
        )
    )

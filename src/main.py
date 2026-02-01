import streamlit as st
from streamlit.delta_generator import DeltaGenerator

from utils.site_viewer_on_map import site_viewer
from utils.plot_frequency import frequency_form
from utils.load_data import survey_data


def main() -> None:
    st.markdown("# Wheatbelt Birds Data Exploration Demo")
    tab_names = [
        "Frequency Plot",
        "Data Viewer",
        "Site Viewer",
    ]
    tabs: dict[str, DeltaGenerator] = {
        tabname: tab_var for tabname, tab_var in zip(tab_names, st.tabs(tab_names))
    }
    with tabs["Frequency Plot"]:
        frequency_form()
    with tabs["Data Viewer"]:
        st.dataframe(survey_data)
    with tabs["Site Viewer"]:
        site_viewer()


if __name__ == "__main__":
    main()

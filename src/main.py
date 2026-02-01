import streamlit as st

from utils.plot_frequency import frequency_form


def main() -> None:
    st.markdown("# Wheatbelt Birds Data Exploration Demo")


if __name__ == "__main__":
    main()
    frequency_form()

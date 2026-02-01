from pathlib import Path

import geopandas as gpd
import pandas as pd

DATA_DIR = Path(__file__).parents[2] / "data"

survey_data = pd.read_csv(DATA_DIR / "SurveyData20260131.csv")
common_names = sorted(survey_data["common_name"].unique())

site_locs = gpd.read_file(DATA_DIR / "wheatbelt_sites_vera.gpkg")
site_locs = site_locs.drop(columns=["Lat", "Long"])
site_locs = site_locs.rename(columns={"Site No": "Site_ID"})
site_locs_3857 = site_locs.to_crs(epsg=3857)

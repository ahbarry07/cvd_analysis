
import geopandas as gpd
import pandas as pd
import numpy as np
import json


# Load data of global CVD and geospatial data
def load_cvd_and_geo_data():


    # 1. load and get usefull column of our dataset
    cols = ["location_name", "cause_name", "measure_name", "metric_name", "sex_name", "age_name", "year", "val"]
    cvd_df = pd.read_csv("data/ihme_gbd2023_cvd_eu_2013_2023.csv", usecols=cols)

    cvd_df["val"] = np.where(cvd_df["metric_name"] == "Number", cvd_df["val"].round(0), cvd_df["val"].round(2))

    # 2. load geomap data
    geo_df = gpd.read_file("data/CNTR_RG_20M_2024_3035.gpkg")[["CNTR_NAME", "COUNTRY_URI", "geometry"]]

    # keep only EU countries
    valid_countries = cvd_df["location_name"].unique()
    geo_df = geo_df[geo_df["CNTR_NAME"].isin(valid_countries)].copy()

    # Converting in GPS coordonnate 
    geo_df = geo_df.to_crs(epsg=4326)
    # geo_df["geometry"] = geo_df["geometry"].simplify(
    #     tolerance=0.01, preserve_topology=True
    # )

    # Get longitude and latitude of countries
    geo_df["lon"] = geo_df.geometry.representative_point().x
    geo_df["lat"] = geo_df.geometry.representative_point().y

    geojson_eu = json.loads(geo_df[["CNTR_NAME", "COUNTRY_URI", "geometry"]].to_json())

    # 3. Merge with the CVD dataframe
    coords_df = geo_df[["CNTR_NAME", "COUNTRY_URI", "lon", "lat"]]
    eu_df = cvd_df.merge(
        coords_df, left_on="location_name", right_on="CNTR_NAME", how="left"
    )

    return eu_df, geojson_eu



# Load data containing specifique CVD
def load_specific_cvd_data():

    cols = ["location_name", "cause_name", "measure_name", "metric_name", "sex_name", "age_name", "year", "val"]
    spec_cvd = pd.read_csv("data/ihme_specific_cardiovascular_diseases_2013_2023.csv", usecols=cols)
    spec_cvd["val"] = spec_cvd["val"].round(2)

    return spec_cvd







def filter_data(df: pd.DataFrame, indicator='Deaths', age='Age-standardized', sex='Both', year="2013-2023"):

    query = f"measure_name == '{indicator}' and age_name == '{age}' and sex_name == '{sex}' and metric_name == 'Rate'" if year == "2013-2023" else f"measure_name == '{indicator}' and age_name == '{age}' and sex_name == '{sex}' and metric_name == 'Rate' and year == {year}"

    filtered_df = df.query(query)

    return filtered_df



def filter_data_by_country(df: pd.DataFrame, country):

    country_data = df.query(f"location_name == '{country}' or location_name == 'European Union'")
    country_data = country_data.sort_values(by="year")
    return country_data
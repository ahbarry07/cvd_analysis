

import streamlit as st
from src.utils import load_cvd_and_geo_data, filter_cvd_data, filter_cvd_data_by_country
from src.build_chart import build_choropleth_map, build_lollip, evolution_of_cvd_burden
from src.analysis import MAP_ANALYSIS, LOLLIPOP_ANALYSIS



st.set_page_config(layout="wide")

st.markdown("""# Overall Cardiovascular Disease Burden \

<p style='text-align: justify; font-size: 20px;'><b>How does the burden of cardiovascular diseases vary across EU countries and population groups, and how has it evolved over time?</b><br>
Explore geographical differences, temporal trends, and variations across sexes and age groups using mortality, prevalence, and incidence indicators.</p>""",unsafe_allow_html=True)


@st.cache_data
def load_cache_data():
    return load_cvd_and_geo_data()

eu_df, geojson_eu = load_cache_data()
# st.sidebar.write("<hr>", unsafe_allow_html=True)
# st.sidebar.write("Specific Country Analysis")

# available filter
measures = eu_df['measure_name'].unique()
years = sorted(eu_df['year'].unique())
sex = sorted(eu_df['sex_name'].unique())
group_ages = sorted(eu_df['age_name'].unique(), reverse=True)
countries = sorted(eu_df['location_name'].unique())
metrics = eu_df['metric_name'].unique()
# st.sidebar.write("Available filter")

# build sidebar filter
selected_indicator = st.sidebar.selectbox("Indicator", options=measures)
selected_year = st.sidebar.slider(label="Years", min_value=min(years), max_value=max(years), value=max(years))
selected_age = st.sidebar.selectbox("Age", options=group_ages)
selected_sex = st.sidebar.radio("Sex", options=sex)


filtered_data = filter_cvd_data(eu_df, selected_indicator, selected_age, selected_sex, selected_year)

# Built choropleth map
fig1 = build_choropleth_map(filtered_data, geojson_eu)

# show the plot
st.plotly_chart(fig1)
# map_analysis = MAP_ANALYSIS.get(selected_indicator)
# st.markdown(map_analysis, unsafe_allow_html=True)

st.write("#")

st.markdown("## Country-Level Analysis", text_alignment="center")
col1, col2, col3, col4 = st.columns(4, gap="large")

selected_country = col1.selectbox("Country", options=countries)
country_data = filter_cvd_data_by_country(eu_df, selected_country)

country_indicator = col2.selectbox("Country Indicator", options=measures)
country_age = col3.selectbox("Country Age", options=group_ages)

country_metric = col4.radio("Metric", metrics)

# Country Analysis

st.write("######")
st.write(f"<h3>How has the cardiovascular disease burden evolved in <span style='text-decoration: underline'>{selected_country}</span> between 2013 and 2023? </h3>", unsafe_allow_html=True)
# st.write("#")

# trend of cvd burden
trend_fig = evolution_of_cvd_burden(country_data, selected_country, country_metric)
st.plotly_chart(trend_fig)
st.write("######")

# build trend chart
# checker, fig2 = plot_evolution_of_cvd(country_data, selected_country, country_metric, country_age, country_indicator)
checker, lol_fig = build_lollip(country_data, selected_country, country_metric, country_age, country_indicator)

if not checker: 
    st.write(f"<h3>No data available for your selection</h3>", unsafe_allow_html=True) 
else: 
    st.plotly_chart(lol_fig)
# lollipop_analysis = LOLLIPOP_ANALYSIS.get(country_indicator)
# st.markdown(lollipop_analysis, unsafe_allow_html=True)


# st.dataframe(df)

st.write("##")
# st.dataframe(filtered_data)
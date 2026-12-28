

import streamlit as st
from src.utils import load_specific_cvd_data, filter_cvd_data
from src.build_chart import spec_cvd_treemap, spec_cvd_trend, bar_disease
from src.analysis import TREEMAP_ANALYSIS



st.set_page_config(layout="wide")

st.markdown("""# Specific Cardiovascular Diseases

<p style='text-align: justify; font-size: 20px;'><b>Which cardiovascular diseases contribute most to the overall cardiovascular burden across EU countries, and how do their contributions differ over time?</b><br>
Explore the contribution of different cardiovascular conditions to the overall burden across EU countries, comparing their mortality, prevalence, and incidence rates and examining how these patterns have changed between 2013 and 2023.</p>""", unsafe_allow_html=True)
st.write("######")

@st.cache_data
def get_spec_cvd_cache_data():
    return load_specific_cvd_data()

spec_cvd_df = get_spec_cvd_cache_data()
# st.dataframe(spec_cvd_df)


# available filter
measures = spec_cvd_df['measure_name'].unique()
years = sorted(spec_cvd_df['year'].unique())
group_ages = sorted(spec_cvd_df['age_name'].unique(), reverse=False)
group_ages.remove("Age-standardized")

# build sidebar filter
selected_indicator = st.sidebar.selectbox("Indicator", options=measures)
selected_year = st.sidebar.slider(label="Years", min_value=min(years), max_value=max(years), value=max(years))
selected_age = st.sidebar.selectbox("Age", options=group_ages)

# tree map
st.subheader("Burden Breakdown by Country and Sex", text_alignment="center")

tree_map = spec_cvd_treemap(spec_cvd_df, selected_indicator, selected_age, selected_year)
st.plotly_chart(tree_map)
# analysis = TREEMAP_ANALYSIS.get(selected_indicator)
# st.markdown(analysis, unsafe_allow_html=True)

st.write("##")

# area chart
st.subheader("Trends in the European Union (2013-2023)", text_alignment="center")
spec_cvd_trend_plot = spec_cvd_trend(spec_cvd_df)
st.plotly_chart(spec_cvd_trend_plot)

st.write("##")

# Bart chart
st.subheader("Country Comparison", text_alignment="center")
bar_data = filter_cvd_data(spec_cvd_df, year=selected_year, indicator=selected_indicator, age=selected_age)
checker, bar_chart = bar_disease(bar_data, year=selected_year, measure=selected_indicator)
if not checker : 
    st.write(f"<h3>No data available for your selection</h3>", unsafe_allow_html=True) 
else : 
    st.plotly_chart(bar_chart)




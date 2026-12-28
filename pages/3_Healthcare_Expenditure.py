
import streamlit as st
from src.utils import (
    economic_data, load_global_cvd_data, load_specific_cvd_data, 
    merge_cvd_and_expenditure, correlation_matrix
)
from src.build_chart import scatter_matrix, expenditure_scatter, heatmap_correlation





st.set_page_config(layout="wide")

st.markdown("""# Healthcare Expenditure \

<p style='text-align: justify; font-size: 20px;'><b>How are healthcare expenditure patterns associated with cardiovascular disease burden across EU countries?</b><br>
Explore healthcare expenditure across different functions, compare spending patterns between EU countries, and investigate their associations with cardiovascular disease indicators.</p>""",unsafe_allow_html=True)



@st.cache_data
def get_economic_health_data():
    return economic_data(), load_global_cvd_data(), load_specific_cvd_data()


df_healthcare_expenditure, df_global_cvd, df_spec_cvd = get_economic_health_data()

matrix = scatter_matrix(df_healthcare_expenditure)
st.plotly_chart(matrix)


st.markdown("###")
st.write("<h2 style='text-align: center;'>Association Analysis: Healthcare Expenditure and Cardiovascular Burden</h2>", unsafe_allow_html=True)
st.markdown("######")

# Scatter
st.subheader("Overall Burden: Expenditure vs. All Cardiovascular Diseases", text_alignment="center")

metrics = df_global_cvd['metric_name'].unique()
years = sorted(df_global_cvd['year'].unique())

# Filter
year = st.sidebar.slider("Year", min_value=min(years), max_value=max(years), value=max(years))
hc_function = st.sidebar.selectbox("Healthcare Function", df_healthcare_expenditure.healthcare_function.unique())
measure = st.sidebar.selectbox("Indicator", df_global_cvd['measure_name'].unique())

data = merge_cvd_and_expenditure(df_global_cvd, df_healthcare_expenditure, year, measure, hc_function)
scatter = expenditure_scatter(data, year, hc_function, measure, "Euro per inhabitant")
st.plotly_chart(scatter)


# Heatmap
st.subheader("Disease-Specific Correlations by Healthcare Function", text_alignment="center")

corr = correlation_matrix(df_spec_cvd, df_healthcare_expenditure, measure, year)
heatmap = heatmap_correlation(corr, year, measure)
st.plotly_chart(heatmap)




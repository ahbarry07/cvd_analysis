

import streamlit as st
from streamlit_plotly_events import plotly_events
from src.utils import load_specific_cvd_data
from src.build_chart import spec_cvd_treemap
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
group_ages = sorted(spec_cvd_df['age_name'].unique(), reverse=True)

# build sidebar filter
selected_indicator = st.sidebar.selectbox("Indicator", options=measures)
selected_year = st.sidebar.slider(label="Years", min_value=min(years), max_value=max(years), value=max(years))
selected_age = st.sidebar.selectbox("Age", options=group_ages)

tree_map, df = spec_cvd_treemap(spec_cvd_df, selected_indicator, selected_age, selected_year)
st.plotly_chart(tree_map)
analysis = TREEMAP_ANALYSIS.get(selected_indicator)
st.markdown(analysis, unsafe_allow_html=True)

st.dataframe(df)










# Question 2 — Quelles maladies cardiovasculaires contribuent le plus au fardeau cardiovasculaire en Europe ?
# Which cardiovascular diseases contribute most to the overall cardiovascular burden across EU countries, and how do their contributions differ over time?

# Cette question te permettra d'aller au-delà de la catégorie générale Cardiovascular diseases et d'étudier les causes spécifiques :
# - Ischaemic Heart Disease
# - Stroke (Cerebrovascular Diseases)
# - Hypertensive Heart Disease
# - Atrial Fibrillation and Flutter
# - Peripheral Arterial Disease

# Visualisations interactives possibles :
# - Treemap pour représenter la contribution de chaque maladie au total.
# - Stacked area chart pour observer l'évolution de la contribution des différentes maladies.
# - Bar chart dynamique pour classer les principales causes par pays.
# - Heatmap pour comparer les maladies et les pays.
# - Sankey diagram pour explorer la répartition des causes selon les mesures, si la structure des données s'y prête.
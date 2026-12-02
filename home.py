import pandas as pd
import streamlit as st
import plotly.express as px



st.set_page_config(layout="wide")

# to customize the font-size of our link
st.markdown("""
    <style>
    /* Navigation links font size */
    [data-testid="stPageLink"] p {
        font-size: 20px !important;
        color: #0047ab;
    }
    </style>
""", unsafe_allow_html=True)

st.title("Cardiovascular Diseases in the European Union (2013–2023)")
st.markdown("### Interactive Epidemiological Data Visualization Dashboard")

st.markdown("## About the Project")
st.write("<p style='text-align: justify; font-size: 20px;'>Cardiovascular diseases (CVD) remain one of the major public health challenges in the European Union. Their impact extends beyond mortality, affecting millions of people through long-term health complications, disability, and increased healthcare needs. \
This project explores the epidemiological burden of cardiovascular diseases across the 27 European Union Member States between 2013 and 2023. Using data from the Institute for Health Metrics and Evaluation (IHME), particularly the Global Burden of Disease (GBD) 2023 study, alongside complementary healthcare expenditure data from Eurostat, the dashboard provides an interactive environment for exploring cardiovascular health patterns across Europe. \
The analysis focuses on three main epidemiological indicators: <b>mortality, prevalence, and incidence</b>. It also considers geographical variations, temporal trends, differences between sexes and age groups, and the contribution of specific cardiovascular conditions.</p>", unsafe_allow_html=True)

st.markdown("""## Project Objectives \

<p style='text-align: justify; font-size: 20px;'> The main objectives of this project are to:\

- Explore the geographical distribution of cardiovascular disease burden across EU Member States.
- Examine changes in mortality, prevalence, and incidence between 2013 and 2023.
- Investigate differences across sexes and age groups.
- Identify the specific cardiovascular conditions contributing to the overall disease burden.
- Explore healthcare expenditure patterns and their association with cardiovascular disease indicators.
- Present epidemiological findings through interactive visualizations to facilitate data exploration and comparison.

</p>""", unsafe_allow_html=True)

st.markdown("## Analytical Questions")

st.write("<p style='text-align: justify; font-size: 20px;'>The dashboard is organized around three main analytical questions. Each question has a dedicated page with interactive visualizations and filters.</p>", unsafe_allow_html=True)

st.markdown("""### 01. Overall Cardiovascular Disease Burden \

<p style='text-align: justify; font-size: 20px;'><b>How does the burden of cardiovascular diseases vary across EU countries and population groups, and how has it evolved over time?</b><br> Explore geographical differences, temporal trends, and variations across sexes and age groups using mortality, prevalence, and incidence indicators.</p>""",unsafe_allow_html=True)

st.page_link(
    "pages/1_CVD_Burden.py",
    label="01 · Overall Cardiovascular Disease Burden",
    icon="🌍",
)


st.markdown("""### 02. Specific Cardiovascular Diseases

<p style='text-align: justify; font-size: 20px;'><b>Which cardiovascular diseases contribute most to the overall cardiovascular burden across EU countries, and how do their contributions differ over time?</b><br>Compare five specific cardiovascular conditions: Ischaemic Heart Disease, Stroke, Hypertensive Heart Disease, Atrial Fibrillation and Flutter, and Lower Extremity Peripheral Arterial Disease.</p>""", unsafe_allow_html=True)

st.page_link(
    "pages/2_Specific_CVDs.py",
    label="02 · Specific Cardiovascular Diseases",
    icon="🫀"
)


st.markdown("""### 03. Healthcare Expenditure

<p style='text-align: justify; font-size: 20px;'><b>How are healthcare expenditure patterns associated with cardiovascular disease burden across EU countries?</b><br> Explore healthcare expenditure across different functions, compare spending patterns between EU countries, and investigate their associations with cardiovascular disease indicators.</p>""", unsafe_allow_html=True)

st.page_link(
    "pages/3_Healthcare_Expenditure.py",
    label="03 · Healthcare Expenditure",
    icon="📊"
)


st.markdown("""## Data Sources

<p style='text-align: justify; font-size: 20px;'>This project combines complementary datasets from three main sources: \

- <b>IHME – Global Burden of Disease 2023:</b> Epidemiological estimates of cardiovascular disease mortality, prevalence, and incidence.
- <b>Eurostat – Health Expenditure by Function (SHA 2011):</b> Healthcare expenditure indicators across EU Member States.
- <b>Eurostat GISCO:</b> Geographical boundaries of European countries used for spatial visualization and mapping.</p>""", unsafe_allow_html=True)



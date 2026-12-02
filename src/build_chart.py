"Here we build some chart that we will use in the notebook file and also in the streamlit app"

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.preprocessing import MinMaxScaler


# ----------------------------- Choropleth_map -----------------------------------------
def build_choropleth_map(df: pd.DataFrame, geojson_eu):
    "Function to build choropleth map "

    # get indicator
    indicator = df["measure_name"].unique().item()
    # get age
    age = df["age_name"].unique().item()
    # get sex
    sex = df["sex_name"].unique().item()
    # get year
    year = df["year"].unique().item() if len(df["year"].unique()) == 1 else "2013-2023"
    # sort data by year for the animation frame
    df = df.sort_values(by="year", ascending=True)

    # Built choropleth map
    fig = px.choropleth_map(
        df,
        geojson=geojson_eu,
        locations="CNTR_NAME",         
        featureidkey="properties.CNTR_NAME",  # Clé correspondante exacte à l'intérieur du GeoJSON
        color="val",
        color_continuous_scale="YlOrRd",
        map_style="carto-positron-nolabels",          
        zoom=2.7,                             
        center={"lat": 53.0, "lon": 13.0},  
        hover_name="location_name",
        hover_data={"val": True, "CNTR_NAME": False },
        labels={"val": f"{indicator} Rate"},
        height=940,
        # width=1300,
        animation_frame="year",
    )


    # Add country URI inside the corresponding country
    fig.add_trace(
        go.Scattermap(
            lat=df["lat"],
            lon=df["lon"],
            mode="text",
            text=df["COUNTRY_URI"],
            textfont=dict(
                size=14,
                color="#000000"
            ),
            textposition="middle center",
            hoverinfo="skip",
            showlegend=False
        )
    )

    fig.update_coloraxes(
        colorbar=dict(
            orientation="h",         # 'h' for horizontal
            yanchor="bottom",        # Secure the bar from below
            y=0.02,                  
            xanchor="center",        
            x=0.5,                   # Centre the bar horizontally
            len=0.6,                 # bar length (it takes 60% of the graph width)
            thickness=15,            # Thickness of the coloured bar in pixels
            bgcolor="rgba(255, 255, 255, 0.8)",  # Fond blanc légèrement transparent
            bordercolor="rgba(0, 0, 0, 0.2)",    # Bordure discrète
            borderwidth=1,
            title=dict(
                text=f"<b>{indicator} Rate</b>",
                side="top",           # Place the title above the horizontal bar
                font=dict(color="#111111", size=13),
            ),
            tickfont=dict(size=12, color="#111111")
        ),
    )
    
    fig.update_layout(
        title={
            'text': (f"Fig1: <b>Cardiovascular Disease {indicator} Rates in the European Union ({year})</b>"
                    f"<br><span style='font-size: 18px; color: gray; padding: 5px'>Age group: {age} | Sex: {sex}</span><br>"),
            'font':{'size':20},
        },
        margin={"r": 0, "t": 80, "l": 0, "b": 0},
        # title_font_size=20,
        # title_x=0.5,
    )

    return fig



# ------------------------------- Trend chart -------------------------------------------
# def plot_evolution_of_cvd(df: pd.DataFrame, country, metric, age, indicator):
#     """Plots the normalised trend over time for cardiovascular disease metrics.

#     This function filters the data according to the chosen metric, groups and aggregates the values by year and by metric, 
#     and then applies a Min-Max normalisation to enable trends to be compared on a single graph.
#     """

#     query = f"metric_name == '{metric}' and location_name == '{country}' and age_name == '{age}' and measure_name == '{indicator}' and sex_name != 'Both'"
#     filtered_df = df.query(query)

#     if filtered_df.empty:
#         return False, None
    
#     min_max_scaler = MinMaxScaler()
#     filtered_df['val_scaled'] = filtered_df.groupby('sex_name')['val'].transform(
#         lambda x: min_max_scaler.fit_transform(x.to_frame())[:,0]
#     )

#     fig = px.line(
#         data_frame=filtered_df,
#         x='year',
#         y='val_scaled',
#         color='sex_name',
#         markers=True,
#         color_discrete_map={
#             'Female': "#EB1BC5",      # Red
#             'Male': '#1976D2',  # Blue
#             # 'Both': '#388E3C'    # Green
#         },
#         hover_data={
#             'measure_name': True,
#             'year': True,
#             'val': True,
#             'val_scaled': False
#         },
#         width=1100,
#         height=600
#     )
#     fig.update_layout(
#         title={
#             'text': (
#                 f"Fig2: <b>Evolution of Cardiovascular Disease Indicators in {country}</b><br>"
#                 f"<span style='font-size: 16px; color: dimgray; padding: 5px'>"
#                 f"Temporal Trends (2013–2023) | Measure: {indicator} | "
#                 f"Age Group: {age} | Metric: {metric}"
#                 f"</span>"
#             ), 
#             'font':{'size':20},
#             # 'x': 0.03,
#             'y': 0.94
#         },
#         margin={'t': 90}
#     )
#     fig.update_xaxes(title='Year')
#     fig.update_yaxes(title=f'Normalized Scale of {metric} metric')


#     return True, fig


# ------------------------------------- Lollipop --------------------------------------------------------------------------
def build_lollip(df:pd.DataFrame, country, metric, age, indicator):

    query = f"metric_name == '{metric}' and location_name == '{country}' and age_name == '{age}' and measure_name == '{indicator}' and sex_name != 'Both'"
    filtered_df = df.query(query).copy()

    if filtered_df.empty:
        return False, None


    fig = px.scatter(
        filtered_df,
        x='year',
        y='val',
        color='sex_name',
        color_discrete_map={
            'Female': "#EB1BC5",      # Red
            'Male': "#1976D2",  # Blue
        },
        
        hover_data={"measure_name": True, "metric_name": True}
    )

    for _, group in filtered_df.groupby('year'):
        if len(group) == 2:  # check if we have 2 groups (male and female)
            val_max = group['val'].max()
            val_min = group['val'].min()
            diff = val_max - val_min
            mid_y = (val_max + val_min) / 2
            year_val = group['year'].iloc[0]

            # 1. Tracer la ligne verticale
            fig.add_trace(
                go.Scatter(
                    x=group['year'],
                    y=group['val'],
                    mode='lines',
                    line=dict(color="#8016BE", width=2),
                    showlegend=False,
                    hoverinfo='skip',
                )
            )

            # 2. Add the diff in the middle
            fig.add_annotation(
                x=year_val,
                y=mid_y,
                text=f"<b>{diff:.1f}<b>",
                showarrow=False,
                xanchor="left",     # Aligne le début du texte sur le point
                xshift=10,           # Décale le texte de 10 pixels vers la droite de la ligne
                font=dict(color="#8016BE", size=15)
            )


    fig.update_traces(marker=dict(size=15))
    fig.update_layout(
        title={
            'text': (
                f"Fig2: <b>Evolution of Cardiovascular Disease Indicators in {country}</b><br>"
                f"<span style='font-size: 16px; color: dimgray; padding: 5px'>"
                f"Temporal Trends (2013–2023) | Measure: {indicator} | "
                f"Age Group: {age} | Metric: {metric}"
                f"</span>"
            ), 
            'font':{'size':20},
            # 'x': 0.03,
            'y': 0.94
        },
        margin={'t': 90}
    )
    # fig.update_traces(mode='lines+markers')
    fig.data = fig.data[::-1] # place the line behind the point
    return True, fig


# ------------------------------------------ Tree map ----------------------------------
def spec_cvd_treemap(df: pd.DataFrame, indicator, age, year):

    filtered_df = df.query(
        "location_name != 'European Union' "
        "and age_name == @age "
        "and measure_name == @indicator "
        "and sex_name != 'Both' "
        "and year == @year"
    ).copy()

    scale_color = "Reds" if indicator == "Deaths" else "Greens" if indicator == "Prevalence" else "Blues"

    fig = px.treemap(
        filtered_df,
        path=[px.Constant("Cardiovascular Disease Type"), "cause_name", "location_name", "sex_name"],
        values="val",
        color="val",
        color_continuous_scale=scale_color,
        height=700,
    )

    fig.update_layout(
        title = {
            'text':(
                f"Fig1: {indicator} Rates by Cardiovascular Disease Type, "
                f"Country and Sex | Age: {age} | Year: {year}"
            ),
            'font': {'size': 20},
            'x': 0.01
        },
        margin = dict(t=50, l=20, r=20, b=20)
    )
    fig.update_traces(textfont_size=20)

    return fig, filtered_df
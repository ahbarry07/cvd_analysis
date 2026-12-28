"Here we build some chart that we will use in the notebook file and also in the streamlit app"

import pandas as pd
import textwrap
import plotly.express as px
import plotly.graph_objects as go
from sklearn.preprocessing import MinMaxScaler

########################################################################
#  Overall Cardiovascular Disease Burden's Graph
########################################################################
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
                text=f"{indicator} Rate",
                side="top",           # Place the title above the horizontal bar
                font=dict(color="#111111", size=13, weight="bold"),
            ),
            tickfont=dict(size=12, color="#111111")
        ),
    )
    
    fig.update_layout(
        title={
            'text': (f"Fig1: Cardiovascular Disease {indicator} Rates in the European Union ({year})"
                    f"<br><span style='font-size: 18px; color: gray; padding: 5px'>Age group: {age} | Sex: {sex}</span><br>"),
            'font':{'size':20, 'weight': "bold"},
        },
        margin={"r": 0, "t": 80, "l": 0, "b": 0},
        # title_font_size=20,
        # title_x=0.5,
    )

    return fig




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
                f"Fig3: <b>Evolution of Cardiovascular Disease Indicators in {country} by Sex</b><br>"
                f"<span style='font-size: 16px; color: dimgray; padding: 5px'>"
                f"Temporal Trends (2013–2023) | Measure: {indicator} | "
                f"Age Group: {age} | Metric: {metric}"
                f"</span>"
            ), 
            'font':{'size':20, 'weight': "bold"},
            # 'x': 0.03,
            'y': 0.94
        },
        margin={'t': 90}
    )
    # fig.update_traces(mode='lines+markers')
    fig.data = fig.data[::-1] # place the line behind the point
    return True, fig



# ------------------------------------------------- Trend chart for specific country ----------------------------------
def evolution_of_cvd_burden(df: pd.DataFrame, country, metric):

    age_group = ["15-49 years", "50-69 years", "70+ years"]

    filtered_df = df.query(
        "location_name == @country " 
        "and metric_name == @metric "
        "and sex_name == 'Both' "
        "and age_name in @age_group"
    ).copy().sort_values("age_name")

    min_max_scaler = MinMaxScaler()
    filtered_df['val_scaled'] = filtered_df.groupby(['measure_name', 'metric_name', 'age_name'])['val'].transform(
        lambda x: min_max_scaler.fit_transform(x.to_frame())[:,0]
    )

    fig = px.line(
        filtered_df,
        x="year",
        y="val_scaled",
        color="measure_name",
        color_discrete_map={
            'Deaths': '#D32F2F',      # Red
            'Prevalence': '#1976D2',  # Blue
            'Incidence': '#388E3C'    # Green
        },
        facet_col="age_name",
        # facet_col_wrap=3,
        hover_data={"val": True, "val_scaled": False, "metric_name": True}
    )
    
    fig.update_layout(
        title={
            'text':(
                f"Fig2: Cardiovascular Burden Trends by Age Group in {country}<br>"
                f"<span style='font-size: 16px; color: dimgray; padding: 5px'> Min-Max normalized values (0–1 scale) for {metric} metric (Both sexes)</span>"
            ),
            'font':{'size':20, 'weight':"bold"},
            # 'x': 0.03,
            'y': 0.94
        },
        margin = dict(t=90, l=10, r=10, b=20)
    )

    return fig



########################################################################
#  Specific Cardiovascular Diseases's Graph
########################################################################

disease_map = {
    "Ischemic heart disease": "#D32F2F",
    "Stroke": "#1976D2",
    "Hypertensive heart disease": "#F57C00",
    "Atrial fibrillation and flutter": "#7B1FA2",
    "Lower extremity peripheral arterial": "#00897B"
}



# ------------------------------------------ Tree map ----------------------------------
def spec_cvd_treemap(df: pd.DataFrame, indicator, age, year):

    filtered_df = df.query(
        "location_name != 'European Union' "
        "and age_name == @age "
        "and measure_name == @indicator "
        "and sex_name != 'Both' "
        "and year == @year "
        "and metric_name == 'Number'"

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
                f"Fig1: Number of {indicator} by Cardiovascular Disease Type, "
                f"Country and Sex | Age: {age} | Year: {year}"
            ),
            'font': {'size': 20, 'weight':"bold"},
            'x': 0.01
        },
        margin = dict(t=50, l=20, r=20, b=20)
    )
    fig.update_traces(textfont_size=20)

    return fig


def spec_cvd_trend(df: pd.DataFrame):
    
    eu_df = df.query(
        "location_name == 'European Union' "
        "and age_name == 'All ages' "
        "and sex_name == 'Both' "
        "and metric_name == 'Number'"
    ).copy()

    min_max_scaler = MinMaxScaler()
    eu_df['val_scaled'] = eu_df.groupby(["cause_name", "measure_name"])['val'].transform(
        lambda val: min_max_scaler.fit_transform(val.to_frame())[:,0]
    )
    eu_df.sort_values("year", inplace=True)

    fig = px.area(
        eu_df,
        x='year',
        y='val',
        color='cause_name',
        facet_col='measure_name',
        facet_col_spacing=0.04,
        color_discrete_map = disease_map,
        hover_data={"val_scaled": False, "val": True}
    )
    fig.update_yaxes(matches=None, showticklabels=True)
    fig.update_layout(
        title={
            'text': (
                f"Fig2: Trends in the burden of cardiovascular diseases in the European Union"
            ),
            'font':{'size': 20, 'weight': "bold"},
            'x': 0.03,
            'y': 0.98,
        }
    )

    return fig



# barchart for specific cvd disease rate comparison between countries
def bar_disease(df_types: pd.DataFrame, year, measure):

    if df_types.empty: return False, None

    fig =  px.bar(
        df_types, 
        x="val",
        y="location_name", 
        color="cause_name",
        color_discrete_map=disease_map,
        orientation="h", 
        height=750,
        labels={"share": "Share (%)", "location_name": "Country",
                "cause_name": "Disease"},
    )
    fig.update_layout(
        title=dict(
            text=f"Fig3: Cardiovascular Disease {measure} Rates by Country ({year})",
            font=dict(size=20, weight="bold"),
            x=0.05
        )
    )
    fig.update_yaxes(categoryorder="total ascending")

    return True, fig




########################################################################
#  Healthcare Expenditure's Graph
########################################################################

# --------------------------------------------------- scatter -----------------------------------

def scatter_matrix(df: pd.DataFrame):

    df['location_name'] = df["location_name"].replace("European Union - 27 countries (from 2020)", "European Union")

    keys = ["year", "location_name", "healthcare_function", "unit"]

    # Grille complète
    grid = (
        df[["year"]].drop_duplicates()
        .merge(df[["location_name"]].drop_duplicates(), how="cross")
        .merge(df[["healthcare_function", "unit"]].drop_duplicates(), how="cross")
    )

    df_full = grid.merge(df, on=keys, how="left").sort_values(["year", "location_name"])

    df_full["function_label"] = df_full.apply(
        lambda row: "<br>".join(textwrap.wrap(row["healthcare_function"], width=18)) # For the graph
                + "<br>(" + row["unit"] + ")",
        axis=1,
    )
    
    df_full["size_plot"] = df_full["expenditure"].fillna(0)

    scatter_fig = px.scatter(
        df_full,
        x="function_label",
        y="location_name",
        size="size_plot",
        color="healthcare_function",
        animation_frame="year",
        hover_data={"expenditure": True, "size_plot": False, "function_label": False,},
        category_orders={"location_name": sorted(df_full["location_name"].unique())},
        height=900,
    )
    scatter_fig.update_xaxes(tickangle=0)

    scatter_fig.update_layout(
        title=dict(
            text="Fig1: Health expenditure by country and by function in the European Union",
            y=0.95,
            x=0.04,
            font=dict(size=20, weight="bold"),
        ),
        margin=dict( b=200),
    )
    scatter_fig.layout.sliders[0].update(y=-0.12, yanchor="top", pad=dict(t=0))

    return scatter_fig



# 1. Dépenses vs charge cardiovasculaire (dataset global)
def expenditure_scatter(df: pd.DataFrame, year, hc_function, measure, unit):

    eu = df[df['location_name'] == 'European Union'].copy()
    df = df.query("location_name != 'European Union'").copy()

    fig = px.scatter(
        data_frame=df,
        x="expenditure", 
        y="val",
        text="location_name", 
        labels={
            "expenditure": f"{hc_function} ({unit})",
            "val": f"{measure} (Rate)"
        },
        height=650,
        template='seaborn'
    )
    fig.add_scatter(
        x=eu["expenditure"], y=eu["val"],
        mode="markers+text", text=["European Union"] ,
        textposition="top center", textfont=dict(color="red"),
        marker=dict(color="red", size=12),showlegend=False,
    )
    fig.update_traces(textposition="top center", selector=dict(mode="markers+text"))
    fig.update_layout(
        title=dict(
            text=f"Fig2: {measure} Rate vs {hc_function} Expenditure ({year})",
            font=dict(size=20, weight="bold"),
            x=0.02
        ),
    )
    

    return fig


# 2. Corrélation fonctions de dépense x maladies (5 types)
def heatmap_correlation(corr, year, measure):

    fig = px.imshow(
        corr, 
        text_auto=".2f",
        zmin=-1, 
        zmax=1, 
        aspect="auto",
        # color_continuous_scale="RdBu_r",
        color_continuous_scale="Greens"
    )
    fig.update_layout(
        title=dict(
            text=f"Fig3: Pearson Correlation: Healthcare Expenditure vs {measure} ({year})",
            font=dict(size=20, weight="bold"),
            x=0.14
        )
    )

    return fig


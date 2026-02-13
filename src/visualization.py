import plotly.express as px

def plot_choropleth(df, year, indicator):
    df_year = df[df["Year"] == year]
    fig = px.choropleth(
        df_year,
        locations="Country Code",
        color=indicator,
        hover_name="Country",
        hover_data={
            "GDP": True,
            "Unemployment": True,
            "Population": True,
            "Country Code": False,
            "Year": False
        },
        color_continuous_scale="Viridis",
        scope="europe",
        labels={
            "GDP": "GDP (Billion €)",
            "Unemployment": "Unemployment Rate (%)",
            "Population": "Population"
        },
        title=f"{indicator} in Europe ({year})"
    )

    fig.update_layout(
        autosize=True,
        title=dict(x=0.5),  # center title
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_scale=5  # zoom in/out (larger value = closer)
        ),
        # width=900,  # increase width
        # height=600   # increase height
        margin=dict(l=0, r=0, t=50, b=0)
    )

    return fig


def plot_line(df, country, indicator, start_year, end_year):
    df_plot = df[
        (df["Country"] == country) &
        (df["Year"] >= start_year) &
        (df["Year"] <= end_year)
    ]
    fig = px.line(
        df_plot,
        x="Year",
        y=indicator,
        title=f"{indicator} for {country} ({start_year}-{end_year})"
    )
    return fig


def plot_compare(df, country1, country2, indicator, start_year, end_year):
    df_plot = df[
        (df["Country"].isin([country1, country2])) &
        (df["Year"] >= start_year) &
        (df["Year"] <= end_year)
    ]

    fig = px.line(
        df_plot,
        x="Year",
        y=indicator,
        color="Country",
        markers=True,
        title=f"{indicator} comparison: {country1} vs {country2}"
    )

    fig.update_layout(
        title_x=0.5,
        xaxis_title="Year",
        yaxis_title=indicator
    )

    return fig


def plot_ranking_table(df, indicator, year, ascending=True):
    rank_df = (
        df[df["Year"] == year]
        .sort_values(by=indicator, ascending=ascending)
    )
    fig = px.bar(
        rank_df,
        x="Country",
        y=indicator,
        title=f"{indicator} ranking in Europe ({year})"
    )
    fig.update_layout(
        xaxis_title="Country",
        yaxis_title=indicator,
        title_x=0.5
    )
    return fig

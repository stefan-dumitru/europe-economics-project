from flask import Flask, render_template, request

from src.data_loader import merge_indicators
from src.analysis import indicator_stats, compare_countries, ranking
from src.visualization import plot_choropleth, plot_line, plot_compare, plot_ranking_table
from src.models.predictor import predict_future
import plotly.express as px
import joblib
import pandas as pd

app = Flask(__name__)

# Load data once at startup
df = merge_indicators()

@app.route("/")
def home():
    indicator = request.args.get("indicator", "GDP")
    year = int(request.args.get("year", 2025))

    fig = plot_choropleth(df, year, indicator)

    countries = sorted(df["Country"].unique())
    indicators = ["GDP", "Unemployment", "Population"]
    years = sorted(df["Year"].unique())

    return render_template(
        "index.html",
        map_html=fig.to_html(full_html=False),
        countries=countries,
        indicators=indicators,
        years=years,
        indicator=indicator,
        year=year
    )

@app.route("/country")
def country_page():
    country = request.args.get("country")
    indicator = request.args.get("indicator")
    start_year = int(request.args.get("start_year"))
    end_year = int(request.args.get("end_year"))

    stats = indicator_stats(df, country, indicator, start_year, end_year)
    fig = plot_line(df, country, indicator, start_year, end_year)

    return render_template(
        "country.html",
        country=country,
        indicator=indicator,
        stats=stats,
        plot_html=fig.to_html(full_html=False)
    )

@app.route("/ranking")
def ranking_page():
    indicator = request.args.get("indicator", "GDP")
    year = int(request.args.get("year", 2025))
    order = request.args.get("order", "desc")

    ascending = True if order == "asc" else False

    fig = plot_ranking_table(df, indicator, year, ascending)

    return render_template(
        "ranking.html",
        plot_html=fig.to_html(full_html=False),
        indicator=indicator,
        year=year,
        order=order
    )

@app.route("/compare")
def compare_page():
    country1 = request.args.get("country1")
    country2 = request.args.get("country2")
    indicator = request.args.get("indicator", "GDP")
    start_year = int(request.args.get("start_year", 2017))
    end_year = int(request.args.get("end_year", 2025))

    fig = None
    if country1 and country2:
        fig = plot_compare(df, country1, country2, indicator, start_year, end_year)

    countries = sorted(df["Country"].unique())

    return render_template(
        "compare.html",
        countries=countries,
        indicator=indicator,
        start_year=start_year,
        end_year=end_year,
        plot_html=fig.to_html(full_html=False) if fig else None
    )

@app.route("/forecast")
def forecast_page():
    countries = sorted(df["Country"].unique())
    indicators = ["GDP", "Population", "Unemployment"]

    country = request.args.get("country")
    indicator = request.args.get("indicator")
    years = int(request.args.get("years")) if request.args.get("years") else None

    table = None
    plot_html = None

    if country and indicator and years:
        predictions = predict_future(df, country, indicator, years_ahead=years)
        forecast_df = pd.DataFrame(predictions)

        table = forecast_df.to_html(index=False)

        fig = px.line(
            forecast_df,
            x="Year",
            y="Prediction",
            title=f"{indicator} Forecast for {country}"
        )
        plot_html = fig.to_html(full_html=False)

    return render_template(
        "forecast.html",
        countries=countries,
        indicators=indicators,
        table=table,
        plot_html=plot_html
    )

if __name__ == "__main__":
    app.run(debug=True)
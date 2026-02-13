import pandas as pd

def indicator_stats(df, country, indicator, start_year, end_year):
    """Compute average, min, max for a country and indicator over a year range."""
    data = df[(df["Country"] == country) & 
              (df["Year"] >= start_year) & 
              (df["Year"] <= end_year)][indicator]
    return {
        "average": round(data.mean(), 2),
        "min": round(data.min(), 2),
        "max": round(data.max(), 2)
    }

def compare_countries(df, country1, country2, indicator, start_year, end_year):
    """Return a dataframe with values for two countries for comparison."""
    comp_df = df[(df["Country"].isin([country1, country2])) &
                 (df["Year"] >= start_year) & 
                 (df["Year"] <= end_year)][["Country", "Year", indicator]]
    return comp_df

def ranking(df, indicator, year, ascending=True):
    """Return countries ranked by an indicator for a specific year."""
    rank_df = df[df["Year"] == year][["Country", indicator]].sort_values(by=indicator, ascending=ascending)
    return rank_df

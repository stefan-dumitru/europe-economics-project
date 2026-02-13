import pandas as pd
import os

# Path to the CSV folder
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

def load_csv(filename):
    """Load a CSV from the data folder."""
    return pd.read_csv(os.path.join(DATA_DIR, filename))

def merge_indicators():
    """Load and merge GDP, unemployment, and population into a single dataframe."""
    
    # Load CSVs
    gdp = load_csv("europe_gdp_2017_2025.csv")
    unemployment = load_csv("europe_unemployment_2017_2025.csv")
    population = load_csv("europe_population_2017_2025.csv")

    # Melt each CSV to long format
    gdp_long = gdp.melt(id_vars=["Country", "Country Code"], var_name="Year", value_name="GDP")
    unemployment_long = unemployment.melt(id_vars=["Country", "Country Code"], var_name="Year", value_name="Unemployment")
    population_long = population.melt(id_vars=["Country", "Country Code"], var_name="Year", value_name="Population")

    # Merge all
    df = gdp_long.merge(unemployment_long, on=["Country", "Country Code", "Year"])
    df = df.merge(population_long, on=["Country", "Country Code", "Year"])

    # Convert Year to int
    df["Year"] = df["Year"].astype(int)

    return df

if __name__ == "__main__":
    df_master = merge_indicators()
    print(df_master.head())

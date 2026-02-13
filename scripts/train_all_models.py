from src.data_loader import merge_indicators
from src.models.train_model import train_country_indicator_model

INDICATORS = ["GDP", "Population", "Unemployment"]

def main():
    df = merge_indicators()

    for country in df["Country"].unique():
        for indicator in INDICATORS:
            print(f"Training model for {country} - {indicator}")
            train_country_indicator_model(df, country, indicator)

    print("✅ All models trained and saved.")

if __name__ == "__main__":
    main()

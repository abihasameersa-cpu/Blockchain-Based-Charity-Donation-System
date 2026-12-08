
import pandas as pd

campaigns = pd.read_csv("cleaned/campaigns_clean.csv")
donations = pd.read_csv("cleaned/donations_clean.csv")
donors = pd.read_csv("cleaned/donors_clean.csv")
distributions = pd.read_csv("data/fund_distributions.csv")

datasets = {
    "CAMPAIGNS": campaigns,
    "DONATIONS": donations,
    "DONORS": donors,
    "FUND DISTRIBUTIONS": distributions
}

for name, df in datasets.items():
    print("\n==============================")
    print(name)
    print("==============================")

    print("Shape:", df.shape)
    print("Columns:", list(df.columns))
    print("\nFirst 3 records:")
    print(df.head(3).to_string(index=False))

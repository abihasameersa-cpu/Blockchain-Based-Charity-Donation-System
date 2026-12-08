import pandas as pd

# Load the datasets
campaigns = pd.read_csv("data/campaigns.csv")
donors = pd.read_csv("data/donors.csv")
donations = pd.read_csv("data/donations.csv")

# Display dataset information
print("===== CAMPAIGNS DATASET =====")
print("Rows:", len(campaigns))
print("Columns:", campaigns.columns.tolist())
print(campaigns.head())

print("\n===== DONORS DATASET =====")
print("Rows:", len(donors))
print("Columns:", donors.columns.tolist())
print(donors.head())

print("\n===== DONATIONS DATASET =====")
print("Rows:", len(donations))
print("Columns:", donations.columns.tolist())
print(donations.head())
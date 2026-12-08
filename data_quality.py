import pandas as pd

# Load datasets
campaigns = pd.read_csv("data/campaigns.csv")
donors = pd.read_csv("data/donors.csv")
donations = pd.read_csv("data/donations.csv")

# Check missing values
print("===== MISSING VALUES =====")

print("\nCampaigns:")
print(campaigns.isnull().sum())

print("\nDonors:")
print(donors.isnull().sum())

print("\nDonations:")
print(donations.isnull().sum())

# Check duplicate records
print("\n===== DUPLICATES =====")

print("Campaign duplicates:", campaigns.duplicated().sum())
print("Donor duplicates:", donors.duplicated().sum())
print("Donation duplicates:", donations.duplicated().sum())

# Check invalid campaign references
print("\n===== ID VALIDATION =====")

valid_campaign_ids = campaigns["id"].tolist()
valid_donor_ids = donors["id"].tolist()

invalid_campaigns = donations[
    donations["campaign_id"].notna() &
    ~donations["campaign_id"].isin(valid_campaign_ids)
]

invalid_donors = donations[
    ~donations["donor_id"].isin(valid_donor_ids)
]

print("Missing campaign IDs:", donations["campaign_id"].isnull().sum())
print("Invalid campaign references:", len(invalid_campaigns))
print("Invalid donor references:", len(invalid_donors))

# Check campaign dates
print("\n===== DATE VALIDATION =====")

campaigns["start_date"] = pd.to_datetime(
    campaigns["start_date"], errors="coerce"
)

campaigns["end_date"] = pd.to_datetime(
    campaigns["end_date"], errors="coerce"
)

invalid_dates = campaigns[
    (campaigns["start_date"].isna()) |
    (campaigns["end_date"].isna()) |
    (campaigns["end_date"] < campaigns["start_date"])
]

print("Invalid campaign date records:", len(invalid_dates))

# Check donation amounts
print("\n===== DONATION AMOUNTS =====")

print("Zero or negative donations:",
      (donations["amount"] <= 0).sum())

print("\nDATA QUALITY CHECK COMPLETED!")
import pandas as pd

campaigns = pd.read_csv("data/campaigns.csv")
donations = pd.read_csv("data/donations.csv")

# Find donations without campaign IDs
missing_campaigns = donations[
    donations["campaign_id"].isna()
]

print("===== DONATIONS WITHOUT CAMPAIGN ID =====")
print(missing_campaigns.to_string(index=False))

# Find campaigns with invalid date order
campaigns["start_date"] = pd.to_datetime(
    campaigns["start_date"], errors="coerce"
)

campaigns["end_date"] = pd.to_datetime(
    campaigns["end_date"], errors="coerce"
)

invalid_dates = campaigns[
    campaigns["start_date"].isna()
    | campaigns["end_date"].isna()
    | (campaigns["end_date"] < campaigns["start_date"])
]

print("\n===== CAMPAIGNS WITH INVALID DATES =====")
print(invalid_dates.to_string(index=False))

print("\nTotal problematic donations:", len(missing_campaigns))
print("Total problematic campaigns:", len(invalid_dates))
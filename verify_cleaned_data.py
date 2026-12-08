
import pandas as pd
from pathlib import Path

folder = Path("cleaned")

campaigns = pd.read_csv(folder / "campaigns_clean.csv")
donations = pd.read_csv(folder / "donations_clean.csv")
donors = pd.read_csv(folder / "donors_clean.csv")

# Check campaign dates
campaigns["start_date"] = pd.to_datetime(
    campaigns["start_date"], errors="coerce"
)
campaigns["end_date"] = pd.to_datetime(
    campaigns["end_date"], errors="coerce"
)

invalid_dates = (
    campaigns["start_date"].isna()
    | campaigns["end_date"].isna()
    | (campaigns["end_date"] < campaigns["start_date"])
)

# Check missing campaign IDs
missing_ids = donations["campaign_id"].isna().sum()

# Check duplicate records
campaign_duplicates = campaigns.duplicated().sum()
donation_duplicates = donations.duplicated().sum()
donor_duplicates = donors.duplicated().sum()

print("\n===== CLEANED DATA VERIFICATION =====")
print("Invalid dates in cleaned campaigns:", invalid_dates.sum())
print("Missing campaign IDs in cleaned donations:", missing_ids)
print("Duplicate campaigns:", campaign_duplicates)
print("Duplicate donations:", donation_duplicates)
print("Duplicate donors:", donor_duplicates)

print("\nVERIFICATION COMPLETED!")

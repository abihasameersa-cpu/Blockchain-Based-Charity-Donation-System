
import pandas as pd
from pathlib import Path

# Original dataset folder
data_folder = Path("data")

# New folder for cleaned datasets
clean_folder = Path("cleaned")
clean_folder.mkdir(exist_ok=True)

# Load original datasets
campaigns = pd.read_csv(data_folder / "campaigns.csv")
donations = pd.read_csv(data_folder / "donations.csv")
donors = pd.read_csv(data_folder / "donors.csv")

# --------------------------------
# 1. CLEAN CAMPAIGN DATES
# --------------------------------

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

campaigns_clean = campaigns[~invalid_dates].copy()
campaigns_invalid = campaigns[invalid_dates].copy()

# Save campaign files
campaigns_clean.to_csv(
    clean_folder / "campaigns_clean.csv", index=False
)

campaigns_invalid.to_csv(
    clean_folder / "campaigns_invalid_dates.csv", index=False
)

# --------------------------------
# 2. HANDLE MISSING CAMPAIGN IDs
# --------------------------------

missing_campaign = donations["campaign_id"].isna()

donations_unassigned = donations[missing_campaign].copy()
donations_assigned = donations[~missing_campaign].copy()

# Separate donations linked to valid campaigns
valid_campaign_ids = campaigns_clean["id"]

linked_to_valid = donations_assigned[
    donations_assigned["campaign_id"].isin(valid_campaign_ids)
].copy()

# Donations linked to campaigns with invalid dates
invalid_campaign_ids = campaigns_invalid["id"]

linked_to_invalid = donations_assigned[
    donations_assigned["campaign_id"].isin(invalid_campaign_ids)
].copy()

# Save donation files
linked_to_valid.to_csv(
    clean_folder / "donations_clean.csv", index=False
)

donations_unassigned.to_csv(
    clean_folder / "donations_missing_campaign.csv", index=False
)

linked_to_invalid.to_csv(
    clean_folder / "donations_invalid_campaign_dates.csv", index=False
)

# --------------------------------
# 3. SAVE DONORS
# --------------------------------

donors.to_csv(clean_folder / "donors_clean.csv", index=False)

# --------------------------------
# 4. CREATE DATA QUALITY REPORT
# --------------------------------

report = pd.DataFrame({
    "Dataset": [
        "Campaigns",
        "Campaigns",
        "Donations",
        "Donations",
        "Donations",
        "Donors"
    ],
    "Category": [
        "Valid dates",
        "Invalid dates",
        "Linked to valid campaigns",
        "Missing campaign ID",
        "Linked to invalid-date campaigns",
        "All donor records"
    ],
    "Records": [
        len(campaigns_clean),
        len(campaigns_invalid),
        len(linked_to_valid),
        len(donations_unassigned),
        len(linked_to_invalid),
        len(donors)
    ]
})

report.to_csv(
    clean_folder / "data_quality_report.csv", index=False
)

# --------------------------------
# 5. DISPLAY RESULTS
# --------------------------------

print("\n===== DATA CLEANING COMPLETED =====")

print("Valid campaigns:", len(campaigns_clean))
print("Invalid-date campaigns:", len(campaigns_invalid))

print("Donations linked to valid campaigns:", len(linked_to_valid))
print("Donations with missing campaign ID:", len(donations_unassigned))
print("Donations linked to invalid-date campaigns:", len(linked_to_invalid))

print("Donors saved:", len(donors))

print("\nCleaned files saved in the 'cleaned' folder.")

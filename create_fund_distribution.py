
import pandas as pd
from pathlib import Path

# Load existing datasets
data_folder = Path("data")

campaigns = pd.read_csv(data_folder / "campaigns.csv")
donations = pd.read_csv(data_folder / "donations.csv") 

# Calculate total donations for each campaign
collected = donations.dropna(subset=["campaign_id"]).groupby(
    "campaign_id"
)["amount"].sum()

# Create fund distribution records
records = []

for _, campaign in campaigns.iterrows():

    campaign_id = campaign["id"]
    total = collected.get(campaign_id, 0)

    if total > 0:
        records.append({
            "distribution_id": len(records) + 1,
            "campaign_id": campaign_id,
            "amount": round(total * 0.70, 2),
            "distribution_date": "2023-12-15",
            "recipient_category": "Education",
            "description": "Simulated charity fund distribution"
        })

# Save new CSV file
df = pd.DataFrame(records)

df.to_csv(data_folder / "fund_distributions.csv", index=False)

print("FUND DISTRIBUTION DATASET CREATED!")
print("Total Records:", len(df))
print(df.head())


import pandas as pd

campaigns = pd.read_csv("data/campaigns.csv")
donations = pd.read_csv("data/donations.csv")
distributions = pd.read_csv("data/fund_distributions.csv")

# Check campaign IDs
valid_ids = campaigns["id"].tolist()

invalid_ids = distributions[
    ~distributions["campaign_id"].isin(valid_ids)
]

# Calculate actual collected donations
collected = donations.dropna(
    subset=["campaign_id"]
).groupby("campaign_id")["amount"].sum()

# Calculate distributed amounts
distributed = distributions.groupby(
    "campaign_id"
)["amount"].sum()

# Check distribution limits
comparison = pd.DataFrame({
    "collected": collected,
    "distributed": distributed
}).fillna(0)

comparison["remaining"] = (
    comparison["collected"] - comparison["distributed"]
)

print("===== DISTRIBUTION VALIDATION =====")

print("Total distributions:", len(distributions))
print("Invalid campaign IDs:", len(invalid_ids))

print("Negative or zero amounts:",
      (distributions["amount"] <= 0).sum())

print("Over-distributed campaigns:",
      (comparison["remaining"] < -0.01).sum())

print("\nTotal collected:",
      round(distributions["campaign_id"].map(collected).sum(), 2))

print("Total distributed:",
      round(distributions["amount"].sum(), 2))

print("\nVALIDATION COMPLETED!")


import streamlit as st
import pandas as pd
from pathlib import Path


st.set_page_config(
    page_title="Charity Donation System",
    page_icon="❤️",
    layout="wide"
)


BASE_DIR = Path(__file__).parent


campaigns = pd.read_csv(BASE_DIR / "cleaned" / "campaigns_clean.csv")
donations = pd.read_csv(BASE_DIR / "cleaned" / "donations_clean.csv")
donors = pd.read_csv(BASE_DIR / "cleaned" / "donors_clean.csv")
distributions = pd.read_csv(BASE_DIR / "data" / "fund_distributions.csv")


st.title("❤️ Blockchain-Based Charity and Donation Transparency System")

st.write("Monitor charity campaigns, donations and fund distributions.")

st.divider()


st.header("Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Campaigns", len(campaigns))
col2.metric("Total Donations", len(donations))
col3.metric("Total Donors", len(donors))
col4.metric("Fund Distributions", len(distributions))

st.divider()


st.header("Dataset Information")

st.subheader("Campaign Records")
st.dataframe(campaigns.head(5), use_container_width=True)

st.subheader("Donation Records")
st.dataframe(donations.head(5), use_container_width=True)

st.subheader("Fund Distribution Records")
st.dataframe(distributions.head(5), use_container_width=True)

st.success("All CSV datasets loaded successfully!")



st.divider()

st.header("📊 Donation Analytics")


donations["amount"] = pd.to_numeric(
    donations["amount"], errors="coerce"
)


st.subheader("Donations by Campaign")

campaign_summary = (
    donations.groupby("campaign_id", as_index=False)["amount"]
    .sum()
    .merge(
        campaigns[["id", "name"]],
        left_on="campaign_id",
        right_on="id",
        how="left"
    )
)

max_amount = campaign_summary["amount"].max()

for _, row in campaign_summary.iterrows():
    st.write(f"{row['name']} — {row['amount']:.2f}")

    if max_amount > 0:
        progress = float(row["amount"] / max_amount)
    else:
        progress = 0.0

    st.progress(progress)

st.caption("Donation amounts are shown in the dataset's original unit.")


st.subheader("Donations by Type")

donation_types = donations["donation_type"].value_counts()

for donation_type, count in donation_types.items():
    st.write(f"{donation_type} — {count}")
    st.progress(float(count / donation_types.max()))



st.divider()

st.header("📋 Campaign Details")

st.write("Complete information about charity campaigns.")

st.dataframe(
    campaigns[
        ["id", "name", "goal_amount", "status", "start_date", "end_date"]
    ],
    use_container_width=True
)



import subprocess
import json

st.divider()

st.header("⛓️ Live Blockchain Information")

try:
    result = subprocess.run(
        ["node", "blockchain_status.js"],
        capture_output=True,
        text=True,
        check=True,
        cwd=BASE_DIR
    )

    blockchain_data = json.loads(result.stdout)

    col1, col2, col3 = st.columns(3)

    col1.metric("Blockchain Network", blockchain_data["network"])
    col2.metric("Chain ID", blockchain_data["chain_id"])
    col3.metric("Campaign ID", blockchain_data["campaign_id"])

    st.subheader("Smart Contract Details")

    st.write("Contract Address:", blockchain_data["contract_address"])
    st.write("Campaign Name:", blockchain_data["campaign_name"])

    col1, col2, col3 = st.columns(3)

    col1.metric("Goal", blockchain_data["goal"] + " ETH")
    col2.metric("Total Raised", blockchain_data["total_raised"] + " ETH")
    col3.metric("Total Distributed", blockchain_data["total_distributed"] + " ETH")

    st.success("Live blockchain data loaded successfully!")

except Exception as e:
    st.error(f"Blockchain connection failed: {e}")


st.divider()

st.header("🔍 Blockchain Transaction Verification")

try:
    result = subprocess.run(
        ["node", "blockchain_transactions.js"],
        capture_output=True,
        text=True,
        check=True,
        cwd=BASE_DIR
    )

    transaction_data = json.loads(result.stdout)

    for tx in transaction_data:
        st.subheader(tx["name"])

        col1, col2 = st.columns(2)

        col1.write("Transaction Hash:")
        col1.code(tx["hash"])

        col2.write("Block Number:")
        col2.write(tx["block_number"])

        if tx["status"] == "SUCCESS":
            st.success("Transaction Verified: SUCCESS")
        else:
            st.error(f"Transaction Status: {tx['status']}")

except Exception as e:
    st.error(f"Transaction verification failed: {e}")


st.divider()

st.header("💰 Fund Distribution Analytics")

st.subheader("Distributions by Recipient Category")

distributions["amount"] = pd.to_numeric(
    distributions["amount"], errors="coerce"
)

category_summary = (
    distributions.groupby("recipient_category")["amount"]
    .sum()
    .reset_index()
)

for _, row in category_summary.iterrows():
    st.write(
        f"{row['recipient_category']} — {row['amount']:.2f}"
    )

st.subheader("Distribution Records")

st.dataframe(
    distributions,
    use_container_width=True
)

st.caption(
    "These distribution records are from the historical dataset "
    "and are separate from live Ganache blockchain transactions."
)
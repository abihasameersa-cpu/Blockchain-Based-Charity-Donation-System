
# Blockchain-Based Charity and Donation Transparency System

## Project Overview
This project is a blockchain-based charity and donation transparency system designed to improve transparency and accountability in charitable fundraising.

It uses a Solidity smart contract deployed on a local Ganache blockchain to record campaign creation, donations, and fund distribution transactions. A Streamlit dashboard provides campaign information, donation analytics, fund distribution records, and live blockchain transaction verification.

## Objectives
- Improve transparency in charity donation records.
- Record donation-related transactions on blockchain.
- Verify transactions through transaction hashes.
- Display campaign and donation analytics.
- Provide a user-friendly dashboard.

## Features
- Charity campaign creation using smart contracts.
- Blockchain-based donation transactions.
- Fund distribution functionality.
- Transaction verification.
- Dataset loading and cleaning.
- Donation analytics by campaign and donation type.
- Fund distribution analytics.
- Live blockchain information.
- Streamlit dashboard.

## Technologies Used
- Python
- Solidity
- Ganache
- Node.js
- ethers.js
- Streamlit
- Pandas
- Git and GitHub

## Project Structure
```text
Blockchain_Charity_System/
│
├── contracts/
├── compiled/
├── data/
├── cleaned/
├── app.py
├── inspect_data.py
├── deploy_contract.js
├── campaign_create.js
├── make_donation.js
├── distribute_funds.js
├── verify_blockchain.js
├── blockchain_status.js
├── blockchain_transactions.js
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository
```bash
git clone https://github.com/abihasameersa-cpu/Blockchain-Based-Charity-Donation-System.git
cd Blockchain_Charity_System
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
```

Activate it on Windows:
```powershell
venv\Scripts\activate
```

### 3. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 4. Install Node.js Dependencies
```bash
npm install ethers
```

### 5. Start Ganache
Start a local Ganache blockchain on:
```text
http://127.0.0.1:7545
```
Use Chain ID 1337.

### 6. Compile and Deploy the Smart Contract
Follow the contract compilation and deployment scripts included in the project.

### 7. Run the Dashboard
```bash
python -m streamlit run app.py
```

## Blockchain Demo Information
- Network: Ganache
- Chain ID: 1337
- Campaign: Education Support
- Campaign ID: 101
- Goal: 2 ETH
- Total Raised: 0.1 ETH
- Total Distributed: 0.05 ETH

These are local blockchain demonstration values, not real-world donations.

## Testing
The project includes scripts for:
- Dataset inspection and validation.
- Blockchain status checking.
- Transaction verification.
- Campaign creation, donation, and fund distribution.

## Dashboard
The Streamlit dashboard displays:
- Dashboard overview.
- Dataset information.
- Donation analytics.
- Campaign details.
- Live blockchain information.
- Transaction verification.
- Fund distribution analytics.

## Important Note
This project uses a local Ganache blockchain for demonstration and testing purposes. It is not connected to the Ethereum mainnet.

## Contributors
## Contributors

- Abiha Sameer
- Kashaf Idrees
- Umer Ziad

## License
Academic project for educational purposes.

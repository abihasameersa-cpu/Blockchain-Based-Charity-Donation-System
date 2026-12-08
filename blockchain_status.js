
const { ethers } = require("ethers");
const fs = require("fs");
const path = require("path");

async function main() {
    
    const provider = new ethers.JsonRpcProvider(
        "http://127.0.0.1:7545"
    );

    
    const abi = JSON.parse(
        fs.readFileSync(
            path.join(__dirname, "compiled", "CharityDonation_abi.json"),
            "utf8"
        )
    );

    const address = fs.readFileSync(
        path.join(__dirname, "compiled", "contract_address.txt"),
        "utf8"
    ).trim();

    
    const contract = new ethers.Contract(
        address,
        abi,
        provider
    );

    
    const network = await provider.getNetwork();

    
    const campaign = await contract.getCampaign(101);

    const data = {
        network: "Ganache",
        chain_id: network.chainId.toString(),
        contract_address: address,
        campaign_id: campaign.id.toString(),
        campaign_name: campaign.name,
        goal: ethers.formatEther(campaign.goalAmount),
        total_raised: ethers.formatEther(campaign.totalRaised),
        total_distributed: ethers.formatEther(campaign.totalDistributed)
    };

    console.log(JSON.stringify(data, null, 2));
}

main().catch((error) => {
    console.error("Blockchain Error:", error.message);
    process.exitCode = 1;
});

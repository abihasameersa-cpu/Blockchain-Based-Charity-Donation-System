
const { ethers } = require("ethers");
const fs = require("fs");
const path = require("path");

async function main() {
    const provider = new ethers.JsonRpcProvider(
        "http://127.0.0.1:7545"
    );

    
    const owner = await provider.getSigner(0);

    
    const recipient = await provider.getSigner(2);
    const recipientAddress = await recipient.getAddress();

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

    const contract = new ethers.Contract(address, abi, owner);

    const campaignId = 101;
    const distributionAmount = ethers.parseEther("0.05");

    console.log("Recipient Address:", recipientAddress);
    console.log("Distributing: 0.05 ETH");

    const tx = await contract.distributeFunds(
        campaignId,
        recipientAddress,
        distributionAmount
    );

    console.log("Transaction Hash:", tx.hash);

    await tx.wait();

    console.log("Funds distributed successfully!");

    const campaign = await contract.getCampaign(campaignId);

    console.log(
        "Total Raised:",
        ethers.formatEther(campaign.totalRaised),
        "ETH"
    );

    console.log(
        "Total Distributed:",
        ethers.formatEther(campaign.totalDistributed),
        "ETH"
    );
}

main().catch((error) => {
    console.error("Distribution failed:", error);
    process.exitCode = 1;
});

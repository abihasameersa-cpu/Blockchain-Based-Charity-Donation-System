
const { ethers } = require("ethers");
const fs = require("fs");
const path = require("path");

async function main() {
    const provider = new ethers.JsonRpcProvider(
        "http://127.0.0.1:7545"
    );

    const signer = await provider.getSigner(0);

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

    const contract = new ethers.Contract(address, abi, signer);

    const campaignId = 101;
    const campaignName = "Education Support";
    const goalAmount = ethers.parseEther("2");

    console.log("Creating campaign...");

    const tx = await contract.createCampaign(
        campaignId,
        campaignName,
        goalAmount
    );

    console.log("Transaction Hash:", tx.hash);

    await tx.wait();

    console.log("Campaign created successfully!");

    const campaign = await contract.getCampaign(campaignId);

    console.log("Campaign ID:", campaign.id.toString());
    console.log("Campaign Name:", campaign.name);
    console.log(
        "Goal Amount:",
        ethers.formatEther(campaign.goalAmount),
        "ETH"
    );
}

main().catch((error) => {
    console.error("Error:", error);
    process.exitCode = 1;
});

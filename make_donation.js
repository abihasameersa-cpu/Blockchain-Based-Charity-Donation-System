
const { ethers } = require("ethers");
const fs = require("fs");
const path = require("path");

async function main() {
    const provider = new ethers.JsonRpcProvider(
        "http://127.0.0.1:7545"
    );

    
    const donor = await provider.getSigner(1);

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

    const contract = new ethers.Contract(address, abi, donor);

    const campaignId = 101;
    const donationAmount = ethers.parseEther("0.1");

    console.log("Donor Address:", await donor.getAddress());
    console.log("Sending Donation: 0.1 ETH");

    const tx = await contract.donate(campaignId, {
        value: donationAmount
    });

    console.log("Transaction Hash:", tx.hash);

    await tx.wait();

    console.log("Donation recorded successfully!");

    const campaign = await contract.getCampaign(campaignId);

    console.log(
        "Total Raised:",
        ethers.formatEther(campaign.totalRaised),
        "ETH"
    );
}

main().catch((error) => {
    console.error("Donation failed:", error);
    process.exitCode = 1;
});

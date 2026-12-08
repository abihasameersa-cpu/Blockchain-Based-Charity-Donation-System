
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

    const contract = new ethers.Contract(address, abi, provider);

    console.log("\n===== BLOCKCHAIN VERIFICATION =====");

    
    const campaign = await contract.getCampaign(101);

    console.log("\nCAMPAIGN DETAILS");
    console.log("ID:", campaign.id.toString());
    console.log("Name:", campaign.name);
    console.log("Goal:", ethers.formatEther(campaign.goalAmount), "ETH");
    console.log("Total Raised:", ethers.formatEther(campaign.totalRaised), "ETH");
    console.log("Total Distributed:", ethers.formatEther(campaign.totalDistributed), "ETH");

    
    const transactions = [
        {
            name: "Campaign Creation",
            hash: "0xc30ad191f31bcf3f4346f015409fd761ec8ad981ebac2c12dd377d37c6101e85"
        },
        {
            name: "Donation",
            hash: "0x23351a9930d77ea8d10cf5100b5acbe82fc87946b02114b210ca213f97f363f0"
        },
        {
            name: "Fund Distribution",
            hash: "0xfe0d64382c951177fcb063f1f99622ce347736e0a84dcd1d2fed6a7eb59caf25"
        }
    ];

    console.log("\nTRANSACTION VERIFICATION");

    for (const transaction of transactions) {
        const receipt = await provider.getTransactionReceipt(transaction.hash);

        console.log("\n" + transaction.name);
        console.log("Transaction Hash:", transaction.hash);
        console.log(
            "Status:",
            receipt && receipt.status === 1 ? "SUCCESS" : "NOT CONFIRMED"
        );
        console.log(
            "Block Number:",
            receipt ? receipt.blockNumber : "Not found"
        );
    }

    console.log("\n===== VERIFICATION COMPLETED =====");
}

main().catch((error) => {
    console.error("Verification failed:", error);
    process.exitCode = 1;
});

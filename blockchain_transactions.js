const { ethers } = require("ethers");

async function main() {
    const provider = new ethers.JsonRpcProvider(
        "http://127.0.0.1:7545"
    );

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

    const results = [];

    for (const tx of transactions) {
        const receipt = await provider.getTransactionReceipt(tx.hash);

        results.push({
            name: tx.name,
            hash: tx.hash,
            status: receipt
                ? (receipt.status === 1 ? "SUCCESS" : "FAILED")
                : "NOT FOUND",
            block_number: receipt ? receipt.blockNumber : null
        });
    }

    console.log(JSON.stringify(results, null, 2));
}

main().catch(error => {
    console.error(error);
    process.exit(1);
});
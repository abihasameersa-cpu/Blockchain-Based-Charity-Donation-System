
const { ethers } = require("ethers");
const fs = require("fs");
const path = require("path");

async function main() {
    // Connect to Ganache
    const provider = new ethers.JsonRpcProvider(
        "http://127.0.0.1:7545"
    );

    const network = await provider.getNetwork();
    console.log("Connected to Chain ID:", network.chainId.toString());

    
    const signer = await provider.getSigner(0);
    console.log("Deployer Address:", await signer.getAddress());

    
    const abi = JSON.parse(
        fs.readFileSync(
            path.join(__dirname, "compiled", "CharityDonation_abi.json"),
            "utf8"
        )
    );

    const bytecode = "0x" + fs.readFileSync(
        path.join(__dirname, "compiled", "CharityDonation.bin"),
        "utf8"
    ).trim();

    
    const factory = new ethers.ContractFactory(
        abi,
        bytecode,
        signer
    );

    console.log("Deploying contract...");

    const contract = await factory.deploy();
    await contract.waitForDeployment();

    const address = await contract.getAddress();

    console.log("Contract deployed successfully!");
    console.log("Contract Address:", address);

    
    fs.writeFileSync(
        path.join(__dirname, "compiled", "contract_address.txt"),
        address
    );
}

main().catch((error) => {
    console.error("Deployment failed:", error);
    process.exitCode = 1;
});

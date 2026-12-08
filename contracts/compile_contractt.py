
import json
import solcx
from pathlib import Path


solcx.set_solc_version("0.8.20")


contract_path = Path("contracts/CharityDonation.sol")
source_code = contract_path.read_text()


compiled_sol = solcx.compile_source(
    source_code,
    output_values=["abi", "bin"]
)


contract_id, contract_interface = compiled_sol.popitem()


Path("compiled").mkdir(exist_ok=True)


with open("compiled/CharityDonation_abi.json", "w") as file:
    json.dump(contract_interface["abi"], file, indent=4)


with open("compiled/CharityDonation.bin", "w") as file:
    file.write(contract_interface["bin"])

print("Contract compiled successfully!")
print("ABI and Bytecode saved in compiled folder.")

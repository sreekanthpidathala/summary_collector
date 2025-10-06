# # aws_inventory/config.py

# """
# Configuration file for AWS Inventory Tool
# """

# # Set this to "all" to automatically detect all active AWS regions,
# # or provide a list like ["us-east-1", "us-west-2", "ap-south-1"]
# REGIONS = "all"

# # Optionally customize cross-account role name
# # CROSS_ACCOUNT_ROLE = "OrganizationAccountAccessRole"

# # Output folder
# OUTPUT_DIR = "output"



# aws_inventory/config.py

# ---- Scan Mode ----
# Choose "organization" or "accounts"
SCAN_MODE = "organization"  # or "accounts"

# ---- AWS Account Selection ----
# When SCAN_MODE = "accounts", only these accounts are scanned
SELECTED_ACCOUNTS = [
    "111111111111",  # example
    "222222222222",
]

# ---- Cross-account Role ----
# Role name to assume in target accounts
CROSS_ACCOUNT_ROLE = "OrganizationAccountAccessRole"

# ---- AWS Regions ----
# Add or remove as needed
REGIONS = [
    "us-east-1",
    "us-west-2",
    "eu-west-1",
]


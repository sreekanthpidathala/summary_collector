# from utils.org_accounts import get_all_accounts
# from utils.fetch_resources import fetch_account_resources
# from utils.export_data import export_to_csv_excel, export_summary

# def main():
#     print("🔍 Fetching AWS accounts from Organization...")
#     accounts = get_all_accounts()
#     # accounts = [{"Id": "self", "Name": "LocalAccount"}]


#     all_data = []

#     for acc in accounts:
#         print(f"➡️  Processing Account: {acc['Name']} ({acc['Id']})")
#         resources = fetch_account_resources(acc["Id"])
#         for r in resources:
#             r["AccountId"] = acc["Id"]
#             r["AccountName"] = acc["Name"]
#             all_data.append(r)

#     print(f"\n✅ Total resources fetched: {len(all_data)}")

#     export_to_csv_excel(all_data)
#     export_summary(all_data)
#     print("📦 Reports generated in output/ folder.")
#     print("   - aws_resources.csv / .xlsx  (detailed)")
#     print("   - aws_resource_summary.csv / .xlsx  (summary)")

# if __name__ == "__main__":
#     main()


# aws_inventory/main.py

import boto3
from utils.org_accounts import get_all_accounts
from utils.fetch_resources import fetch_account_resources
from utils.export_data import export_to_csv_excel, export_summary
from config import SCAN_MODE, SELECTED_ACCOUNTS

def main():
    session = boto3.Session()
    all_data = []

    if SCAN_MODE == "organization":
        print("🔍 Scanning entire AWS Organization...")
        accounts = get_all_accounts(session)
    elif SCAN_MODE == "accounts":
        print(f"🔍 Scanning selected accounts: {SELECTED_ACCOUNTS}")
        accounts = SELECTED_ACCOUNTS
    else:
        raise ValueError("Invalid SCAN_MODE in config.py (use 'organization' or 'accounts')")

    for account_id in accounts:
        print(f"→ Fetching resources for Account: {account_id}")
        resources = fetch_account_resources(session, account_id)
        all_data.extend(resources)

    export_to_csv_excel(all_data)
    export_summary(all_data)
    print("✅ Export complete: aws_resources.csv and aws_resources.xlsx")

if __name__ == "__main__":
    main()

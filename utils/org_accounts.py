# from .aws_client import get_client

# def get_all_accounts(session):
#     """
#     Returns all active AWS accounts in the organization.
#     """
#     org = get_client("organizations")
#     paginator = org.get_paginator("list_accounts")
#     accounts = []
#     for page in paginator.paginate():
#         for acc in page["Accounts"]:
#             if acc["Status"] == "ACTIVE":
#                 accounts.append({"Id": acc["Id"], "Name": acc["Name"]})
#     return accounts


# aws_inventory/utils/org_accounts.py

def get_all_accounts(session):
    org_client = session.client("organizations")
    accounts = []
    paginator = org_client.get_paginator("list_accounts")
    for page in paginator.paginate():
        for acct in page["Accounts"]:
            if acct["Status"] == "ACTIVE":
                accounts.append({"Id": acc["Id"], "Name": acc["Name"]})
    return accounts


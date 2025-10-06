from .aws_client import get_client
from config import REGIONS
import boto3

def get_all_regions():
    """Fetch all available AWS regions using EC2 API."""
    ec2 = boto3.client("ec2", region_name="us-east-1")
    regions = ec2.describe_regions(AllRegions=False)["Regions"]
    return [r["RegionName"] for r in regions]


def get_target_regions():
    """
    Determine which regions to scan based on config.
    """
    if isinstance(REGIONS, str) and REGIONS.lower() == "all":
        return get_all_regions()
    elif isinstance(REGIONS, list):
        return REGIONS
    else:
        raise ValueError("Invalid REGIONS value in config.py — must be 'all' or a list of region names.")


def fetch_account_resources(account_id):
    """
    Fetches resources for a given AWS account across target regions.
    """
    # role_arn = f"arn:aws:iam::{account_id}:role/{CROSS_ACCOUNT_ROLE}"
    regions = get_target_regions()
    all_resources = []

    for region in regions:
        try:
            print(f"   🌎 Scanning region: {region}")
            # client = get_client("resourcegroupstaggingapi", region=region, role_arn=role_arn)
            client = get_client("resourcegroupstaggingapi", region=region)

            paginator = client.get_paginator("get_resources")
            for page in paginator.paginate(ResourcesPerPage=100):
                for r in page.get("ResourceTagMappingList", []):
                    arn = r.get("ResourceARN")
                    service = arn.split(":")[2] if ":" in arn else "unknown"

                    all_resources.append({
                        "ResourceARN": arn,
                        "Service": service,
                        "Region": region,
                        "Tags": {t["Key"]: t["Value"] for t in r.get("Tags", [])}
                    })
        except Exception as e:
            print(f"   ⚠️  Failed region {region}: {e}")

    # Handle global services separately
    try:
        # client_global = get_client("resourcegroupstaggingapi", region="us-east-1", role_arn=role_arn)
        client_global = get_client("resourcegroupstaggingapi", region="us-east-1")
        paginator = client_global.get_paginator("get_resources")
        for page in paginator.paginate(ResourcesPerPage=100):
            for r in page.get("ResourceTagMappingList", []):
                arn = r.get("ResourceARN")
                service = arn.split(":")[2] if ":" in arn else "unknown"
                if service in ["s3", "cloudfront", "iam", "route53"]:
                    all_resources.append({
                        "ResourceARN": arn,
                        "Service": service,
                        "Region": "global",
                        "Tags": {t["Key"]: t["Value"] for t in r.get("Tags", [])}
                    })
    except Exception as e:
        print(f"   ⚠️  Global scan failed: {e}")

    return all_resources



# from .aws_client import get_client
# import boto3

# def get_all_regions():
#     """
#     Return a list of all active AWS regions.
#     """
#     ec2 = boto3.client("ec2", region_name="us-east-1")
#     regions = ec2.describe_regions(AllRegions=False)["Regions"]
#     return [r["RegionName"] for r in regions]


# def fetch_account_resources(account_id):
#     """
#     Fetches all resources for the given AWS account from all active regions.
#     Uses resourcegroupstaggingapi per region.
#     """
#     role_arn = f"arn:aws:iam::{account_id}:role/OrganizationAccountAccessRole"
#     regions = get_all_regions()
#     all_resources = []

#     for region in regions:
#         try:
#             print(f"   🌎 Scanning region: {region}")
#             client = get_client("resourcegroupstaggingapi", region=region, role_arn=role_arn)

#             paginator = client.get_paginator("get_resources")
#             for page in paginator.paginate(ResourcesPerPage=100):
#                 for r in page.get("ResourceTagMappingList", []):
#                     arn = r.get("ResourceARN")
#                     service = arn.split(":")[2] if ":" in arn else "unknown"

#                     all_resources.append({
#                         "ResourceARN": arn,
#                         "Service": service,
#                         "Region": region,
#                         "Tags": {t["Key"]: t["Value"] for t in r.get("Tags", [])}
#                     })
#         except Exception as e:
#             print(f"   ⚠️  Failed region {region}: {e}")

#     # Handle global services (S3, IAM, CloudFront)
#     try:
#         client_global = get_client("resourcegroupstaggingapi", region="us-east-1", role_arn=role_arn)
#         paginator = client_global.get_paginator("get_resources")
#         for page in paginator.paginate(ResourcesPerPage=100):
#             for r in page.get("ResourceTagMappingList", []):
#                 arn = r.get("ResourceARN")
#                 service = arn.split(":")[2] if ":" in arn else "unknown"
#                 if service in ["s3", "cloudfront", "iam", "route53"]:
#                     all_resources.append({
#                         "ResourceARN": arn,
#                         "Service": service,
#                         "Region": "global",
#                         "Tags": {t["Key"]: t["Value"] for t in r.get("Tags", [])}
#                     })
#     except Exception as e:
#         print(f"   ⚠️  Global scan failed: {e}")

#     return all_resources


# from .aws_client import get_client

# def fetch_account_resources(account_id):
#     """
#     Fetches all resource ARNs from a given AWS account using Tagging API.
#     """
#     # role_arn = f"arn:aws:iam::{account_id}:role/OrganizationAccountAccessRole"
#     # client = get_client("resourcegroupstaggingapi", role_arn=role_arn)
#     client = get_client("resourcegroupstaggingapi")

#     paginator = client.get_paginator("get_resources")
#     resources = []

#     for page in paginator.paginate(ResourcesPerPage=100):
#         for r in page.get("ResourceTagMappingList", []):
#             resource_data = {
#                 "ResourceARN": r.get("ResourceARN"),
#                 "Service": r.get("ResourceARN").split(":")[2] if ":" in r.get("ResourceARN") else "Unknown",
#                 "Region": r.get("ResourceARN").split(":")[3] if ":" in r.get("ResourceARN") else "global",
#                 "Tags": {t["Key"]: t["Value"] for t in r.get("Tags", [])}
#             }
#             resources.append(resource_data)

#     return resources

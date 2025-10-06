import boto3

def get_client(service, region="us-east-1", role_arn=None):
    """
    Returns a boto3 client, optionally assuming a role in another account.
    """
    if role_arn:
        sts = boto3.client("sts")
        creds = sts.assume_role(
            RoleArn=role_arn,
            RoleSessionName="awsInventorySession"
        )["Credentials"]

        return boto3.client(
            service,
            region_name=region,
            aws_access_key_id=creds["AccessKeyId"],
            aws_secret_access_key=creds["SecretAccessKey"],
            aws_session_token=creds["SessionToken"]
        )
    else:
        return boto3.client(service, region_name=region)

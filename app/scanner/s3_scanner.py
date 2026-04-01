import boto3
import json

def check_s3_public_buckets():
    # S3 client to list buckets
    s3_client = boto3.client("s3")
    
    # Get all buckets in account
    response = s3_client.list_buckets()
    buckets = response["Buckets"]
    
    findings = []
    
    for bucket in buckets:
        bucket_name = bucket["Name"]
        
        try:
            # Check public access block settings
            public_access = s3_client.get_public_access_block(
                Bucket=bucket_name
            )
            config = public_access["PublicAccessBlockConfiguration"]
            
            # If any of these are False, bucket could be public
            is_blocked = (
                config["BlockPublicAcls"] and
                config["IgnorePublicAcls"] and
                config["BlockPublicPolicy"] and
                config["RestrictPublicBuckets"]
            )
            
            if is_blocked:
                findings.append({
                    "bucket": bucket_name,
                    "public": False,
                    "risk": "LOW"
                })
            else:
                findings.append({
                    "bucket": bucket_name,
                    "public": True,
                    "risk": "HIGH"
                })
                
        except Exception as e:
            # If no public access block config exists, bucket may be public
            findings.append({
                "bucket": bucket_name,
                "public": "UNKNOWN",
                "risk": "HIGH",
                "reason": str(e)
            })
    
    # Print findings
    for finding in findings:
        print(f"Bucket: {finding['bucket']}, Public: {finding['public']}, Risk: {finding['risk']}")
    
    # Save findings
    with open("s3_findings.json", "w") as f:
        json.dump(findings, f, indent=4, default=str)
    
    print(f"\nTotal buckets scanned: {len(findings)}")
check_s3_public_buckets()
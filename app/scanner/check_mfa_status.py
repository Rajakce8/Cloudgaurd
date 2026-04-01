import boto3
import json

def check_mfa_status():
    client = boto3.client("iam")
    response = client.list_users()
    users = response["Users"]

    findings = []

    for user in users:
        username = user["UserName"]
        mfa_response = client.list_mfa_devices(UserName=username)
        mfa_devices = mfa_response["MFADevices"]

        if len(mfa_devices) == 0:
            findings.append({"username": username, "mfa_enabled": False, "risk" : "High"})
        else:
                findings.append({"username": username,
                "mfa_enabled": True,
                "risk": "Low"}) 

    for finding in findings:
        print(f"User: {finding['username']}, MFA Enabled: {finding['mfa_enabled']}, Risk: {finding['risk']}")

    with open("mfa_finding","w") as f:
        json.dump(findings,f,indent=4,default=str)
    print(f"\nTotal users scanned: {len(findings)}")
check_mfa_status()

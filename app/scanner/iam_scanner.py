import boto3
import json

def list_iam_users():
    client = boto3.client("iam")
    response = client.list_users()
    users = response["Users"]

    for user in users:
        print(f"username: {user['UserName']}, Created: {user['CreateDate']} ")

    with open("iam_users.json","w") as f:
        json.dump(users,f,indent=4,default=str)

    print(f"total users found: {len(users)}")


list_iam_users()


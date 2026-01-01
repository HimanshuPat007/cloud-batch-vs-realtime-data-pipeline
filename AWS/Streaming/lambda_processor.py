import json

def lambda_handler(event, context):
    for record in event["Records"]:
        payload = json.loads(record["kinesis"]["data"])
        print("Processed event:", payload)

    return {"status": "success"}

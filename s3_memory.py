import json
import boto3

s3 = boto3.client("s3")

BUCKET_NAME = "mcp-aws-memory-agent"
OBJECT_KEY = "data/user_memory.json"


def save_memory_to_s3(memory: str):

    memories = get_memories_from_s3()

    memories.append(memory)

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=OBJECT_KEY,
        Body=json.dumps(
            {"memories": memories},
            indent=2
        ),
        ContentType="application/json"
    )

    with open("user_memory.json", "w") as f:
        json.dump({"memories": memories}, f, indent=2)


def get_memories_from_s3():

    try:
        response = s3.get_object(
            Bucket=BUCKET_NAME,
            Key=OBJECT_KEY
        )

        data = json.loads(
            response["Body"].read().decode("utf-8")
        )

        return data.get("memories", [])

    except Exception:
        log_message("Error", "Failed to retrieve memories from S3.")
        return []
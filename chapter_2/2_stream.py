import boto3
from dotenv import load_dotenv

#MODEL_ID="us.anthropic.claude-3-7-sonnet-20250219-v1:0"
MODEL_ID="us.anthropic.claude-sonnet-4-5-20250929-v1:0"

load_dotenv()

client = boto3.client("bedrock-runtime")

response = client.converse_stream(
    modelId=MODEL_ID,
    messages=[{
        "role": "user",
        "content": [{
            "text": "いろは歌を詠んで"
            }]
        }]
    )
    
for event in response.get("stream", []):
    if "contentBlockDelta" in event:
        chunk = event["contentBlockDelta"]["delta"]["text"]
        print(chunk, end='')
    
print("")
    
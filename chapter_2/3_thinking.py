import boto3
from dotenv import load_dotenv

#MODEL_ID="us.anthropic.claude-3-7-sonnet-20250219-v1:0"
MODEL_ID="us.anthropic.claude-sonnet-4-5-20250929-v1:0"

load_dotenv()

client = boto3.client("bedrock-runtime")

response = client.converse(
    modelId=MODEL_ID,
    messages=[{
        "role": "user",
        "content": [{
            "text": "こんにちは"
            }]
        }],
    additionalModelRequestFields={
        "thinking": {
            "type": "enabled",
            "budget_tokens": 1024
            
        }    
    }
)


for content in response["output"]["message"]["content"]:
    if "reasoningContent" in content:
        print("<thinking>")
        print(content["reasoningContent"]["reasoningText"]["text"])
        print("</thinking>")
    elif "text" in content:
        print(content["text"])


import boto3
from dotenv import load_dotenv

#MODEL_ID="us.anthropic.claude-3-7-sonnet-20250219-v1:0"
MODEL_ID="us.anthropic.claude-sonnet-4-5-20250929-v1:0"

'''
AWS Bedrock のページに記載されている MODEL ID は
anthropic.claude-3-7-sonnet-20250219-v1:0
だが、us.xxxx としないと
botocore.errorfactory.ValidationException: An error occurred (ValidationException) when calling the Converse operation: Invocation of model ID anthropic.claude-3-7-sonnet-20250219-v1:0 with on-demand throughput isn’t supported. Retry your request with the ID or ARN of an inference profile that contains this model.
というエラーが出る
'''

load_dotenv()

client = boto3.client("bedrock-runtime")

response = client.converse(
    modelId=MODEL_ID,
    messages=[{
        "role": "user",
        "content": [{
            "text": "こんにちは"
            }]
        }]
    )
   
for content in response["output"]["message"]["content"]: 
    print(content["text"])

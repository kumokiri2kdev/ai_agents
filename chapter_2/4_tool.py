import boto3
import json
import urllib.request
from dotenv import load_dotenv

#MODEL_ID="us.anthropic.claude-3-7-sonnet-20250219-v1:0"
MODEL_ID="us.anthropic.claude-sonnet-4-5-20250929-v1:0"

load_dotenv()

client = boto3.client("bedrock-runtime")

def get_japanese_holidays(year):
    """指定された都市の日本の祝日を取得する"""
    URL = f"https://holidays-jp.github.io/api/v1/{year}/date.json"
    with urllib.request.urlopen(URL) as response:
        data = response.read()
        holidays = json.loads(data)
        
    return holidays
    
tools = [{
    "toolSpec": {
        "name": "get_japanese_holidays",
        "description": "指定された年の日本の祝日一覧を取得します",
        "inputSchema": {
            "json": {
                "type": "object",
                "properties": {
                    "year": {
                        "type": "integer",
                        "description": "祝日を取得したい年（例: 2024）"
                    }
                },
                "required": ["year"]
            }
        }
    }
}]


'''
１回目の推論
'''
print("【推論１回目】")
user_input = input("ユーザーの入力: ")
print(user_input)

response = client.converse(
    modelId=MODEL_ID,
    messages=[{
        "role": "user",
        "content": [{"text" : user_input}]
    }],
    toolConfig={"tools": tools}
)


# 初回のレスポンスを処理
message = response["output"]["message"]

tool_use = None

for content_item in message["content"]:
    if "toolUse" in content_item:
        tool_use = content_item["toolUse"]
        print("ツール要求: ", tool_use)
        print()
        break


'''
２回目の推論
'''
if tool_use:
    year = tool_use['input']['year']
    holidays = get_japanese_holidays(year)
    tool_result = {
        "year": year,
        "holidays": holidays,
        "count": len(holidays)
    }
    print("【アプリから直接、ツールを実行して結果を取得】")
    print(tool_result)
    print()
    
    messages = [
        {
            "role": "user",
            "content": [{"text": user_input}]
        },
        {
            "role": "assistant",
            "content": message["content"]
        },
        {
            "role": "user",
            "content": [{
                "toolResult": {
                    "toolUseId": tool_use["toolUseId"],
                    "content": [{
                        "json": tool_result
                    }]
                }
            }]
        }
    ]
    
    # ２回目の回答
    final_response = client.converse(
        modelId = MODEL_ID,
        messages = messages,
        toolConfig = {"tools" : tools}
    )
    
    output = final_response["output"]["message"]["content"][0]["text"]
    
    print("【推論２回目】")
    print("ユーザーの入力: （ツール実行結果)")
    print("LLM の回答", output)
    
    
    
    
import feedparser
import asyncio
import streamlit as st
from strands import Agent, tool
from dotenv import load_dotenv

MODEL_ID="us.anthropic.claude-sonnet-4-5-20250929-v1:0"

load_dotenv()

@tool
def get_aws_updates(service_name: str) -> list:
    feed = feedparser.parse("https://aws.amazon.com/about-aws/whats-new/recent/feed/")
    result = []
    
    for entry in feed.entries:
        if service_name.lower() in entry.title.lower():
            result.append({
                "published": entry.get("published", "n/a"),
                "summary": entry.get("summary", "")
            })
            
            if len(result) >= 3:
                break
            
    return result
    

agent = Agent(
    model=MODEL_ID,
    tools = [get_aws_updates]
)


st.title("AWSアップデート確認くん")
service_name = st.text_input("アップデートを知りたいAWSサービス名を入力してください！：")

async def process_stream(service_name, container):
    text_holder = container.empty()
    response = ""
    prompt = f"AWSの{service_name}の最新アップデートを日付付きで要約して。"
    
    async for chunk in agent.stream_async(prompt):
        if isinstance(chunk, dict):
            event = chunk.get("event", {})
            
            if "contentBlockStart" in event:
                tool_use = event["contentBlockStart"].get("start", {}).get("toolUse", {})
                tool_name = tool_use.get("name")
                
                if response:
                    text_holder.markdown(response)
                    response = ""
                    
                container.info(f"🔧 {tool_name} ツールを実行中...")
                text_holder = container.empty()
                
            if text := chunk.get("data"):
                response += text
                text_holder.markdown(response)
                
if st.button("確認"):
    if service_name:
        with st.spinner("アップデートを確認中..."):
            container = st.container()
            asyncio.run(process_stream(service_name, container))
            
            
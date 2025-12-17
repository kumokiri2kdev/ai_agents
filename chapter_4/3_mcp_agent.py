import asyncio
import operator
import os
from langchain.chat_models import init_chat_model
from langchain_core.messages import AnyMessage, AIMessage, HumanMessage, SystemMessage
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from pydantic import BaseModel
from typing import Annotated, Dict, List, Union

from dotenv import load_dotenv

MODEL_ID="us.anthropic.claude-sonnet-4-5-20250929-v1:0"

load_dotenv()

mcp_client = None
tools = None
llm_with_tools = None

async def initialize_llm():
    global mcp_client, tools, llm_with_tools
    
    mcp_client = MultiServerMCPClient(
        {
            "file-system": {
                "command": "npx",
                "args": [
                    "-y",
                    "@modelcontextprotocol/server-filesystem",
                    "./"
                ],
                "transport": "stdio",
            },
            "aws-knowledge-mcp-server": {
                "url": "https://knowledge-mcp.global.api.aws",
                "transport": "streamable_http"
            }
        }    
    )
    
    tools = await mcp_client.get_tools()
    
    llm_with_tools = init_chat_model(
        model=MODEL_ID,
        model_provider="bedrock_converse"
    ).bind_tools(tools)
    
class AgentState(BaseModel):
    messages: Annotated[list[AnyMessage], operator.add]
    
system_prompt = """
あなたの責務はAWSドキュメントを検索し、Markdown形式としてファイルを出力することです。
- ファイル名は、result.md としてください。
- 検索後、Markdown形式に変換してください。
- 検索は最大で２回までとし、その時点での情報を出力してください。

"""
#system_prompt = "./test.md に「hello」と1行だけ書き込んでください。本文は出力せず、必ずファイルに保存してください。"

async def agent(state: AgentState) -> Dict[str, list[AIMessage]]:
    response = await llm_with_tools.ainvoke(
        [SystemMessage(system_prompt)] + state.messages    
    )

    return {"messages": [response]}
    
    
def route_node(state: AgentState) -> Union[str]:
    last_message = state.messages[-1]
    if not isinstance(last_message, AIMessage):
        raise ValueError("「AIMessage」以外のメッセージです。遷移が不正な可能性があります。")
    if not last_message.tool_calls:
        return END
        
    return "tools"
    
    
async def main():
    
    await initialize_llm()
    
    builder = StateGraph(AgentState)
    builder.add_node("agent", agent)
    builder.add_node("tools", ToolNode(tools))

    builder.add_edge(START, "agent")
    builder.add_conditional_edges(
        "agent", route_node)
    builder.add_edge("tools", "agent")
    
    
    graph = builder.compile(name="ReAct Agent")
    
    question = "Bedrockで利用可能なモデルプロバイダーを教えて！"
    #question = "hello"
    response = await graph.ainvoke(
        {
            "messages": [HumanMessage(question)]
        }    
    )
    
    print(response)
    
    return response
    
asyncio.run(main())


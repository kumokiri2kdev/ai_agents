import operator
from pydantic import BaseModel
from typing import Annotated, Literal, Dict, Any
from langgraph.graph import StateGraph, START, END

class State(BaseModel):
    id: int
    messages : Annotated[list[str], operator.add]
    
    
builder = StateGraph(State)

def search_web(state: State) -> Dict[str, Any]:
    return {"id": state.id, "messages": ["WebSearch"]}
    
def summarize(state: State) -> Dict[str, Any]:
    return {"id": state.id, "messages": ["Summarizer"]}
    
def save_record(state: State) -> Dict[str, Any]:
    return {"id": state.id, "messages": ["Recorder"]}
    
def routing_function(state: State) -> Literal["Summarizer", "Recorder"]:
    if state.id == 123:
        return "Summarizer"
    else:
        return "Recorder"
        
builder.add_node("WebSearch", search_web)
builder.add_node("Summarizer", summarize)
builder.add_node("Recorder", save_record)

builder.add_edge(START, "WebSearch")
builder.add_conditional_edges("WebSearch", routing_function)
builder.add_edge("Summarizer", END)
builder.add_edge("Recorder", END)

graph = builder.compile()

response = graph.invoke({"id": 123, "messages": ["start"]})
print(response)

response = graph.invoke({"id": 124, "messages": ["start"]})
print(response)


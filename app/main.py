from fastapi import FastAPI
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from qdrant_client import QdrantClient
from neo4j import GraphDatabase

app = FastAPI()

# --- setup models + db ---
llm = ChatOpenAI(model="gpt-4o-mini")
qdrant = QdrantClient(host="localhost", port=6333)
neo4j_driver = GraphDatabase.driver("bolt://localhost:7687", auth=("neo4j", "password"))

# --- define multi-agent workflow ---
def researcher(state): 
    return {"research": f"Find info about {state['query']}"}

def analyst(state):
    return {"analysis": f"Analyzing {state.get('research', '')}"}

def critic(state):
    return {"critique": f"Checking assumptions in {state.get('analysis', '')}"}

workflow = StateGraph(dict)
workflow.add_node("researcher", researcher)
workflow.add_node("analyst", analyst)
workflow.add_node("critic", critic)

workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "analyst")
workflow.add_edge("analyst", "critic")
workflow.add_edge("critic", END)

graph = workflow.compile()

@app.get("/ask")
async def ask(query: str):
    result = graph.invoke({"query": query})
    return result

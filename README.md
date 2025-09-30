# Knowledge_Navigator

**Multi-Agent Research & Analysis Platform**  
A full-stack system where multiple AI agents collaborate to gather, analyze, and reason over knowledge using RAG (Retrieval-Augmented Generation), Neo4j knowledge graphs, and vector databases.  

---

## Features

- Multi-agent orchestration using **LangGraph**:
  - Researcher Agent: fetches and retrieves relevant knowledge
  - Analyst Agent: summarizes and reasons over data
  - Critic Agent: validates and challenges insights
- **Hybrid RAG pipeline** combining:
  - Vector database (semantic search)
  - Neo4j (graph-based relational reasoning)
- **React.js dashboard** for real-time visualization of agent workflows and knowledge graphs
- Streaming responses and agent memory for interactive, stateful reasoning

---

## Tech Stack

- **Backend**: Python, FastAPI, LangGraph, LangChain, Neo4j, Qdrant (or other vector DB)
- **Frontend**: React.js, Axios, Recharts
- **Databases**: Neo4j (graph), Qdrant (vector embeddings)
- **Deployment**: Uvicorn for API, React dev server

---

## Setup Instructions

### Backend
```bash
cd knowledge-navigator-backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# 🕸️ LangGraph Multi-Agent: Researcher + Writer

A Streamlit app powered by **LangGraph** and **Groq (Llama models)** where two
agent nodes collaborate in a graph: one researches a topic via web search,
the other writes a polished Markdown article from those findings.

This project follows an industry-standard separation of concerns instead of
one monolithic script.

## 📁 Project Structure

```
langgraph-researcher-writer/
├── app.py            # Streamlit UI (presentation layer only)
├── graph.py          # Builds & compiles the LangGraph StateGraph
├── nodes.py          # Node functions (researcher, writer) as factories
├── state.py          # Shared AgentState (TypedDict) schema
├── tools.py          # External tools (DuckDuckGo web search)
├── config.py         # Env loading + app/model constants
├── requirements.txt  # Python dependencies
├── .env.example       # Template for required env vars
└── README.md
```

| Layer | File | Responsibility |
|---|---|---|
| UI | `app.py` | Renders Streamlit widgets, collects input, displays results |
| Orchestration | `graph.py` | Wires nodes into a `StateGraph`, defines edges/entry point |
| Logic | `nodes.py` | Business logic for each agent step (LLM calls) |
| Data contract | `state.py` | Defines the shape of data passed between nodes |
| I/O | `tools.py` | Web search integration (DuckDuckGo) |
| Config | `config.py` | Environment variables, model list, defaults |

This mirrors a typical production LangGraph app layout: **state**, **nodes**,
**graph**, and **app/UI** are all independent, testable modules.

## 🔀 LangGraph Workflow

```mermaid
flowchart LR
    START([START]) --> R[["🔎 researcher node<br/>search_web() + LLM summarize"]]
    R -->|"AgentState.research"| W[["✍️ writer node<br/>LLM writes Markdown article"]]
    W -->|"AgentState.article"| END([END])

    subgraph State["AgentState (shared)"]
        S1["topic: str"]
        S2["research: str"]
        S3["article: str"]
    end

    R -.writes.-> S2
    W -.reads.-> S2
    W -.writes.-> S3
```

**Flow explanation:**
1. **Entry point** → `researcher` node.
2. `researcher` node calls `search_web(topic)` (DuckDuckGo) then asks the
   Groq LLM to summarize results into `state["research"]`.
3. Edge `researcher -> writer` passes the updated state forward.
4. `writer` node reads `state["research"]` and asks the LLM to draft a
   Markdown article into `state["article"]`.
5. Edge `writer -> END` completes the graph run.
6. `app.py` calls `graph.invoke(...)` and renders `result["research"]` and
   `result["article"]`.

## ⚙️ Setup

### 1. Clone / copy the project files

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Copy `.env.example` to `.env` and add your Groq API key:
```bash
cp .env.example .env
```
```env
GROQ_API_KEY=your_groq_api_key_here
```
Get a free key at [console.groq.com/keys](https://console.groq.com/keys).

Alternatively, you can paste the API key directly into the sidebar at runtime.

### 5. Run the app
```bash
streamlit run app.py
```

## 🧠 Models Supported
- `llama-3.3-70b-versatile`
- `llama-3.1-8b-instant`

Configurable in `config.py` under `AVAILABLE_MODELS`.

## 🧪 Extending

- **Add a new agent step** (e.g. an "editor" node): define it in `nodes.py`
  as a factory function, register it in `graph.py` with `add_node` and wire
  the appropriate edges.
- **Swap the search tool**: modify or replace `tools.py` without touching
  node/graph logic.
- **Unit test nodes**: since node factories accept an injected `llm`, you can
  pass a fake/mock chat model in tests without hitting the Groq API.
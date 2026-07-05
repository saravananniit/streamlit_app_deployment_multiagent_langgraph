"""
graph.py
--------
Assembles the LangGraph StateGraph: wires nodes together, defines
edges/entry point, and compiles the final runnable graph.

Flow:
    researcher -> writer -> END
"""

from langchain_groq import ChatGroq
from langgraph.graph import END, StateGraph
from langgraph.graph.state import CompiledStateGraph

from config import DEFAULT_TEMPERATURE
from nodes import make_researcher_node, make_writer_node
from state import AgentState


def build_graph(model_name: str, api_key: str) -> CompiledStateGraph:
    """Construct and compile the researcher -> writer LangGraph graph.

    Args:
        model_name: Groq model identifier (e.g. "llama-3.3-70b-versatile").
        api_key: Groq API key used to authenticate the ChatGroq client.

    Returns:
        A compiled LangGraph graph ready to `.invoke(...)`.
    """
    llm = ChatGroq(model=model_name, api_key=api_key, temperature=DEFAULT_TEMPERATURE)

    researcher_node = make_researcher_node(llm)
    writer_node = make_writer_node(llm)

    graph = StateGraph(AgentState)
    graph.add_node("researcher", researcher_node)
    graph.add_node("writer", writer_node)

    graph.set_entry_point("researcher")
    graph.add_edge("researcher", "writer")
    graph.add_edge("writer", END)

    return graph.compile()
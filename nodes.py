"""
nodes.py
--------
LangGraph node definitions. Each node is a pure function of
`AgentState -> partial state dict`. Nodes are built via factory
functions so the underlying LLM instance can be injected, which
keeps this module easy to unit test (pass in a fake LLM) and
decoupled from Streamlit / config concerns.
"""

from typing import Callable

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import HumanMessage, SystemMessage

from state import AgentState
from tools import search_web

NodeFn = Callable[[AgentState], dict]

RESEARCHER_SYSTEM_PROMPT = (
    "You are a Senior Research Analyst. Summarize the web search results "
    "into clear bullet points of key facts, stats, and sources."
)

WRITER_SYSTEM_PROMPT = (
    "You are a skilled Content Writer. Using the research notes, write a "
    "well-structured Markdown article with an introduction, 2-3 sections "
    "with headings, and a conclusion. 400-600 words."
)


def make_researcher_node(llm: BaseChatModel) -> NodeFn:
    """Build the researcher node bound to a specific LLM instance."""

    def researcher_node(state: AgentState) -> dict:
        topic = state["topic"]
        search_results = search_web(topic)

        messages = [
            SystemMessage(content=RESEARCHER_SYSTEM_PROMPT),
            HumanMessage(
                content=f"Topic: {topic}\n\nWeb search results:\n{search_results}"
            ),
        ]
        response = llm.invoke(messages)
        return {"research": response.content}

    return researcher_node


def make_writer_node(llm: BaseChatModel) -> NodeFn:
    """Build the writer node bound to a specific LLM instance."""

    def writer_node(state: AgentState) -> dict:
        topic = state["topic"]
        research = state["research"]

        messages = [
            SystemMessage(content=WRITER_SYSTEM_PROMPT),
            HumanMessage(content=f"Topic: {topic}\n\nResearch notes:\n{research}"),
        ]
        response = llm.invoke(messages)
        return {"article": response.content}

    return writer_node
"""
state.py
--------
Defines the shared state schema that flows through every node
in the LangGraph graph.
"""

from typing import TypedDict


class AgentState(TypedDict):
    """State passed between nodes in the graph.

    Attributes:
        topic: The user-provided topic to research and write about.
        research: Summarized research notes produced by the researcher node.
        article: Final Markdown article produced by the writer node.
    """

    topic: str
    research: str
    article: str
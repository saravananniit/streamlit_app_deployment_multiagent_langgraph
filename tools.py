"""
tools.py
--------
External tools used by graph nodes (e.g. web search).
Keeping tools separate makes them easy to swap, mock, or test
independently of the LangGraph nodes that call them.
"""

from config import MAX_SEARCH_RESULTS


def _get_search_clients():
    """Return available DuckDuckGo client classes in preferred order."""
    clients = []

    try:
        from ddgs import DDGS as DDGSClient  # type: ignore

        clients.append(DDGSClient)
    except Exception:
        pass

    try:
        from duckduckgo_search import DDGS as LegacyDDGSClient  # type: ignore

        clients.append(LegacyDDGSClient)
    except Exception:
        pass

    return clients


def search_web(query: str, max_results: int = MAX_SEARCH_RESULTS) -> str:
    """Search the web via DuckDuckGo and return a formatted text block.

    Args:
        query: The search query string.
        max_results: Maximum number of results to fetch.

    Returns:
        A formatted string of title/snippet/url per result, or a
        "no results" message if nothing was found.
    """
    query = (query or "").strip()
    if not query:
        return "No results found."

    for client_cls in _get_search_clients():
        try:
            with client_cls() as ddgs:
                results = list(ddgs.text(query, max_results=max_results))
            if results:
                return "\n\n".join(
                    (
                        f"Title: {r.get('title') or 'Untitled'}\n"
                        f"Snippet: {r.get('body') or r.get('snippet') or r.get('description') or ''}\n"
                        f"URL: {r.get('href') or r.get('url') or ''}"
                    )
                    for r in results
                )
        except Exception:
            continue

    return "No results found."
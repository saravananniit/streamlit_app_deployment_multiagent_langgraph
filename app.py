"""
app.py
------
Streamlit UI entrypoint. Responsible only for presentation and user
interaction — all agent/graph logic lives in graph.py / nodes.py.

Run with:
    streamlit run app.py
"""

import streamlit as st

from config import AVAILABLE_MODELS, DEFAULT_MODEL, GROQ_API_KEY_ENV, PAGE_ICON, PAGE_TITLE
from graph import build_graph

st.set_page_config(page_title=PAGE_TITLE, page_icon=PAGE_ICON)
st.title(f"{PAGE_ICON} LangGraph Multi-Agent: Researcher + Writer")
st.caption("Two agent nodes collaborate in a graph: one researches, the other writes.")

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Groq API Key", type="password", value=GROQ_API_KEY_ENV)
    model_name = st.selectbox("Model", AVAILABLE_MODELS, index=AVAILABLE_MODELS.index(DEFAULT_MODEL))
    st.markdown("---")
    st.markdown("Get a free Groq key at console.groq.com/keys")

topic = st.text_input(
    "Enter a topic to research and write about:",
    placeholder="e.g. The future of solar energy",
)
run_button = st.button("Run Agents", type="primary")

if run_button:
    if not api_key:
        st.error("Please enter your Groq API key in the sidebar.")
    elif not topic:
        st.error("Please enter a topic.")
    else:
        with st.spinner("Agents are working... this may take a minute."):
            try:
                app_graph = build_graph(model_name, api_key)
                result = app_graph.invoke({"topic": topic, "research": "", "article": ""})

                st.success("Done!")
                with st.expander("🔍 Research Notes"):
                    st.markdown(result["research"])
                st.markdown("## Article")
                st.markdown(result["article"])
            except Exception as e:
                st.error(f"Something went wrong: {e}")
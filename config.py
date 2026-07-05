"""
config.py
---------
Centralized configuration for the app: environment loading,
default model settings, and constants shared across modules.
"""

import os

from dotenv import load_dotenv

load_dotenv()

# ---- Groq / LLM settings -----------------------------------------------
GROQ_API_KEY_ENV = os.getenv("GROQ_API_KEY", "")

AVAILABLE_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
]
DEFAULT_MODEL = AVAILABLE_MODELS[0]
DEFAULT_TEMPERATURE = 0.3

# ---- Search settings ----------------------------------------------------
MAX_SEARCH_RESULTS = 5

# ---- Streamlit page settings --------------------------------------------
PAGE_TITLE = "LangGraph: Researcher + Writer"
PAGE_ICON = "🕸️"
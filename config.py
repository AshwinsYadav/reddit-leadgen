# config.py
# Loads all settings and secrets from .env in one place.
# Every other file imports from here instead of touching os.environ directly.

import os
import sys
from dotenv import load_dotenv

load_dotenv()


def get_required(key):
    """Fetch a required env var, or stop the program with a clear error."""
    value = os.getenv(key)
    if not value:
        print(f"[CONFIG ERROR] Missing required setting: {key}. Check your .env file.")
        sys.exit(1)
    return value


def get_optional(key, default=None):
    """Fetch an optional env var, falling back to a default if not set."""
    return os.getenv(key, default)


# --- Reddit API ---
REDDIT_CLIENT_ID = get_required("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = get_required("REDDIT_CLIENT_SECRET")
REDDIT_USERNAME = get_required("REDDIT_USERNAME")
REDDIT_PASSWORD = get_required("REDDIT_PASSWORD")
REDDIT_USER_AGENT = get_optional("REDDIT_USER_AGENT", "RedLead/1.0 by u/" + REDDIT_USERNAME)

# --- Ollama (local AI) ---
OLLAMA_MODEL = get_optional("OLLAMA_MODEL", "llama3.1")
OLLAMA_URL = get_optional("OLLAMA_URL", "http://localhost:11434")

# --- Gmail (for daily summary) ---
GMAIL_ADDRESS = get_required("GMAIL_ADDRESS")
GMAIL_APP_PASSWORD = get_required("GMAIL_APP_PASSWORD")
NOTIFY_EMAIL = get_optional("NOTIFY_EMAIL", GMAIL_ADDRESS)

# --- Database ---
DB_PATH = get_optional("DB_PATH", "leads.db")

# --- Subreddits to monitor ---
SUBREDDITS = [
    "smallbusiness",
    "Entrepreneur",
    "automation",
    "sysadmin",
    "juststart",
    "SaaS",
]

# --- Keywords to match ---
KEYWORDS = [
    "automation",
    "n8n",
    "zapier",
    "make.com",
    "workflow",
    "repetitive tasks",
    "crm",
    "ai automation",
]

# --- Lead score threshold for a "high quality" lead ---
LEAD_SCORE_THRESHOLD = 70
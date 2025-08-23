from functools import lru_cache

from src.core.graph import DailyAgent
from langchain_openai import ChatOpenAI


@lru_cache
def get_daily_agent() -> DailyAgent:
    """Get the daily agent instance."""
    return DailyAgent(model=ChatOpenAI(model="gpt-4.1"))

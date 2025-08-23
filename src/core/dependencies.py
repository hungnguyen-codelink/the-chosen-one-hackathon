from functools import lru_cache

from src.core.daily_agent import DailyAgent
from src.core.long_term_agent import LongtermAgent
from langchain_openai import ChatOpenAI


@lru_cache
def get_daily_agent() -> DailyAgent:
    """Get the daily agent instance."""
    return DailyAgent(model=ChatOpenAI(model="gpt-4.1"))

@lru_cache
def get_longterm_agent() -> LongtermAgent:
    """Get the longterm agent instance."""
    return LongtermAgent(model=ChatOpenAI(model="gpt-4.1"))
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import InMemorySaver

from src.core.agents.daily_agent import DailyAgent

in_memory_saver = InMemorySaver()

class ConversationGraph:
    def __init__(self) -> None:
        self.daily_agent = DailyAgent(model="gpt-4o-mini")
    
    def _daily_agent_call(self):
        return
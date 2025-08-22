from langgraph.prebuilt import create_react_agent

from .base_agent import BaseAgent
from src.core.tools.handoff import transfer_to_long_term_agent
from src.core.tools.daily_agent import get_recovery_plan, get_research_papers, list_available_users

class DailyAgent(BaseAgent):
    def __init__(self, model: str) -> None:
        super().__init__(model=model)
        self.tools = [transfer_to_long_term_agent, get_recovery_plan, get_research_papers, list_available_users]
        self.agent = create_react_agent(
            llm=self.model,
            tools=self.tools,
            verbose=True,
        )

    def _invoke(self, message: str) -> str:
        response = self.agent.invoke(message)

    def _stream(self, message: str) -> str:
        return "Daily agent streamed"
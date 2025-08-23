from typing import List, Dict, Any
import os
import json
from enum import Enum, auto

from langchain_openai import ChatOpenAI
from langchain_core.runnables import Runnable
from langchain_core.prompts import PromptTemplate
from langchain_core.language_models.chat_models import BaseChatModel
from langgraph.graph import END, START, StateGraph, MessagesState
from pydantic import Field
from src.core.prompts.daily_agent import daily_analysis_prompt, daily_suggestion_prompt
from src.core.settings import settings
from src.schemas.daily_training import DailyTrainingSuggestionResponse, DailyAgentSuggestion
from src.core.tools.daily_agent import load_daily_training_research, format_research_for_daily_prompt, extract_user_characteristics_from_logs, get_user_training_logs

os.environ["OPENAI_API_KEY"] = settings.OPENAI_API_KEY

class DailyAgentState(MessagesState):
    # Input data
    training_logs: List[Dict[str, Any]] = Field(default_factory=list)
    user_profile: Dict[str, Any] = Field(default_factory=dict)
    
    # Research integration
    paper_index: int = Field(default=0)
    
    # Analysis results
    training_analysis: str = ""
    daily_suggestions: List[DailyTrainingSuggestionResponse] = Field(default_factory=list)


class TrainingAnalysis(Runnable):
    def __init__(self, model: BaseChatModel):
        self.model = model
        self.prompt_template = PromptTemplate.from_template(daily_analysis_prompt)

    def generate_prompt(self, state: DailyAgentState) -> str:
        # Extract user characteristics
        user_characteristics = extract_user_characteristics_from_logs(state["training_logs"])
        
        # Match research
        research_db = load_daily_training_research(state["paper_index"])
        research_findings = format_research_for_daily_prompt(research_db)
        
        # Store matched research in state
        state["matched_research_papers"] = research_db
        
        prompt = self.prompt_template.format(
            training_logs=json.dumps(state["training_logs"], indent=2),
            user_characteristics=json.dumps(user_characteristics, indent=2),
            research_findings=research_findings
        )
        return prompt
    
    def invoke(self, state: DailyAgentState):
        prompt = self.generate_prompt(state)
        response = self.model.invoke(prompt)
        return {
            "training_analysis": response.content
        }

class DailySuggestionAgent(Runnable):
    def __init__(self, model: BaseChatModel):
        self.model = model
        self.prompt_template = PromptTemplate.from_template(daily_suggestion_prompt)
        self.structured_model = self.model.with_structured_output(DailyTrainingSuggestionResponse)

    def generate_prompt(self, state: DailyAgentState) -> str:
        # Format research findings
        research_findings = format_research_for_daily_prompt(state.get("matched_research_papers", []))
        
        prompt = self.prompt_template.format(
            training_analysis=state.get("training_analysis", "No analysis available"),
            training_logs=json.dumps(state["training_logs"], indent=2),
            research_findings=research_findings
        )
        return prompt
    
    def invoke(self, state: DailyAgentState):
        prompt = self.generate_prompt(state)
        try:
            response = self.structured_model.invoke(prompt)
            return {
                "daily_suggestions": response
            }
        except Exception as e:
            # Fallback if structured output fails
            print(f"Structured output failed: {e}")
            raw_response = self.model.invoke(prompt)
            # Create a basic response structure
            fallback_suggestions = []
            for log in state["training_logs"]:
                fallback_suggestions.append(
                    DailyTrainingSuggestionResponse(
                        date=log["date"],
                        claims=[
                            DailyAgentSuggestion(
                                type="intensity",
                                modified_value="Reduce by 10%",
                                reasoning="General precautionary adjustment based on analysis",
                                reference="Training analysis recommendations"
                            )
                        ]
                    )
                )
            return {
                "daily_suggestions": fallback_suggestions
            }

class DailyAgentNode(Enum):
    training_analysis = auto()
    daily_suggestions = auto()

class DailyAgent:
    def __init__(self, model: BaseChatModel):
        self.graph = StateGraph(DailyAgentState)
        self.graph_nodes = DailyAgentNode
        self.model = model
        self.compiled_graph = self._compile_graph()

    def _add_graph_nodes(self):
        self.graph.add_node(
            self.graph_nodes.training_analysis.name,
            TrainingAnalysis(model=self.model).invoke
        )
        
        self.graph.add_node(
            self.graph_nodes.daily_suggestions.name,
            DailySuggestionAgent(model=self.model).invoke
        )

    def _add_graph_edges(self):
        # Start with training analysis
        self.graph.add_edge(
            start_key=START,
            end_key=self.graph_nodes.training_analysis.name
        )
        
        # Analysis feeds into suggestions
        self.graph.add_edge(
            start_key=self.graph_nodes.training_analysis.name,
            end_key=self.graph_nodes.daily_suggestions.name
        )
        
        # End after suggestions
        self.graph.add_edge(
            start_key=self.graph_nodes.daily_suggestions.name,
            end_key=END
        )
    
    def _compile_graph(self):
        self._add_graph_nodes()
        self._add_graph_edges()
        return self.graph.compile()
        
    def invoke(self, training_logs: List[Dict[str, Any]], paper_index: int) -> DailyTrainingSuggestionResponse:
        """Run the daily agent and return structured suggestions"""
        inputs = {"training_logs": training_logs, "paper_index": paper_index}
        result = self.compiled_graph.invoke(inputs)
        return result.get("daily_suggestions", DailyTrainingSuggestionResponse(date="", claims=[]))

if __name__ == "__main__":
    model = ChatOpenAI(
        model="gpt-4.1",
        api_key=settings.OPENAI_API_KEY
    )
    
    # Create daily agent
    daily_agent = DailyAgent(model=model)
    
    # Example input data
    sample_training_logs = get_user_training_logs("2025-08-22", "2025-08-23")

    print(sample_training_logs)
    
    # Run the agent
    suggestions = daily_agent.invoke(sample_training_logs, paper_index=0)

    print(suggestions)
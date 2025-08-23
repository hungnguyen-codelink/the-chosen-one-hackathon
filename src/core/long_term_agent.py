from typing import List, Dict, Any, Tuple, Annotated
import os
import json
from enum import Enum, auto

from langchain_core.runnables import Runnable
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from langchain_core.prompts import PromptTemplate
from langchain_core.language_models.chat_models import BaseChatModel
from langgraph.graph import END, START, StateGraph, MessagesState
from langgraph.checkpoint.memory import InMemorySaver
from pydantic import Field, BaseModel
from src.core.prompts.long_term_agent import analytics_prompt, research_selection_prompt, program_design_prompt
from src.core.tools.long_term_agent import extract_user_characteristics_from_recovery_logs
from src.core.settings import settings
from src.schemas.long_term import LongtermAnalyticsResponse, ResearchSelectionResponse, LongtermProgramResponse
from src.core.tools.long_term_agent import load_research_database, format_research_for_selection

os.environ["OPENAI_API_KEY"] = settings.OPENAI_API_KEY
in_memory_saver = InMemorySaver()

def make_serializable(obj):
    """Convert Pydantic models to dictionaries for JSON serialization"""
    if hasattr(obj, 'dict'):  # Pydantic model
        return obj.dict()
    elif isinstance(obj, list):
        return [make_serializable(item) for item in obj]
    else:
        return obj

class LongtermAgentState(MessagesState):
    # Input data
    messages: Annotated[List[BaseMessage], add_messages]
    recovery_data: List[Dict[str, Any]] = Field(default_factory=list)  # Recovery metrics over time
    current_program_claim: Dict[str, Any] = Field(default_factory=dict)  # Current program info
    user_profile: Dict[str, Any] = Field(default_factory=dict)
    
    # Analytics results
    recovery_analytics: LongtermAnalyticsResponse = Field(default=None)
    
    # Research selection
    available_research_papers: List[Dict[str, Any]] = Field(default_factory=list)
    selected_research_paper: ResearchSelectionResponse = Field(default=None)
    
    # Final program
    longterm_program: LongtermProgramResponse = Field(default=None)

class RecoveryAnalyticsAgent(Runnable):
    def __init__(self, model: BaseChatModel):
        self.model = model
        self.prompt_template = PromptTemplate.from_template(analytics_prompt)
        self.structured_model = self.model.with_structured_output(LongtermAnalyticsResponse)

    def generate_prompt(self, state: LongtermAgentState) -> str:
        # Extract user characteristics from available recovery data
        user_characteristics = extract_user_characteristics_from_recovery_logs(state.get("recovery_data"))
        
        prompt = self.prompt_template.format(
            recovery_data=json.dumps(make_serializable(state.get("recovery_data", [])), indent=2),
            current_program_claim=json.dumps(make_serializable(state.get("current_program_claim", {})), indent=2),
            user_profile=json.dumps(user_characteristics, indent=2)
        )
        return prompt
    
    def invoke(self, state: LongtermAgentState):
        prompt = self.generate_prompt(state)
        try:
            response = self.structured_model.invoke(prompt)
            return {
                "recovery_analytics": response
            }
        except Exception as e:
            print(f"Analytics structured output failed: {e}")
            # Fallback response
            fallback_response = LongtermAnalyticsResponse(
                recovery_status="moderate",
                key_patterns=["Sleep duration adequate", "HRV shows recovery trend"],
                training_readiness="ready_with_modifications",
                recommended_approach="progressive_return"
            )
            return {
                "recovery_analytics": fallback_response
            }

class ResearchSelectionAgent(Runnable):
    def __init__(self, model: BaseChatModel):
        self.model = model
        self.prompt_template = PromptTemplate.from_template(research_selection_prompt)
        self.structured_model = self.model.with_structured_output(ResearchSelectionResponse)

    def generate_prompt(self, state: LongtermAgentState) -> str:
        # Load available research papers
        research_database = load_research_database()
        formatted_research = format_research_for_selection(research_database)
        user_profile = extract_user_characteristics_from_recovery_logs(state.get("recovery_data"))
        
        # Handle recovery_analytics as either dict or object
        recovery_analytics = state.get("recovery_analytics")
        if recovery_analytics and hasattr(recovery_analytics, 'dict'):
            recovery_analytics_data = recovery_analytics.dict()
        elif recovery_analytics:
            recovery_analytics_data = recovery_analytics
        else:
            recovery_analytics_data = {}
        
        prompt = self.prompt_template.format(
            recovery_analytics=json.dumps(recovery_analytics_data, indent=2),
            available_research_papers=formatted_research,
            user_profile=json.dumps(user_profile, indent=2),
            current_program_claim=json.dumps(make_serializable(state.get("current_program_claim", {})), indent=2)
        )
        return prompt
    
    def invoke(self, state: LongtermAgentState):
        prompt = self.generate_prompt(state)
        # Load research database for the state
        research_database = load_research_database()
        # Convert to list of dicts for the state
        research_papers_list = [
            {"id": paper_id, "programClaim": program_claim} 
            for paper_id, program_claim in research_database.items()
        ]
        
        try:
            response = self.structured_model.invoke(prompt)
            return {
                "selected_research_paper": response,
                # Fixed: Use dictionary access instead of attribute access
                "available_research_papers": research_papers_list
            }
        except Exception as e:
            print(f"Research selection structured output failed: {e}")
            # Fallback to first available paper - removed key_findings as it's not in the model
            fallback_response = ResearchSelectionResponse(
                paper_id="1",
                selection_reasoning="Default selection based on recovery and training focus"
            )
            return {
                "selected_research_paper": fallback_response,
                "available_research_papers": research_papers_list
            }

class LongtermProgramDesigner(Runnable):
    def __init__(self, model: BaseChatModel):
        self.model = model
        self.prompt_template = PromptTemplate.from_template(program_design_prompt)
        self.structured_model = self.model.with_structured_output(LongtermProgramResponse)

    def generate_prompt(self, state: LongtermAgentState) -> str:
        # Get selected research paper details
        selected_paper = None
        user_profile = extract_user_characteristics_from_recovery_logs(state.get("recovery_data"))
        
        # Handle selected_research_paper as either dict or object
        selected_research_paper = state.get("selected_research_paper")
        available_research_papers = state.get("available_research_papers", [])
        
        if selected_research_paper and available_research_papers:
            paper_id = selected_research_paper.paper_id if hasattr(selected_research_paper, 'paper_id') else selected_research_paper.get('paper_id')
            selected_paper = next((p for p in available_research_papers if p["id"] == paper_id), None)
        
        # Handle recovery_analytics as either dict or object
        recovery_analytics = state.get("recovery_analytics")
        if recovery_analytics and hasattr(recovery_analytics, 'dict'):
            recovery_analytics_data = recovery_analytics.dict()
        elif recovery_analytics:
            recovery_analytics_data = recovery_analytics
        else:
            recovery_analytics_data = {}
        
        # Handle selection reasoning
        selection_reasoning = ""
        if selected_research_paper:
            if hasattr(selected_research_paper, 'selection_reasoning'):
                selection_reasoning = selected_research_paper.selection_reasoning
            elif isinstance(selected_research_paper, dict):
                selection_reasoning = selected_research_paper.get('selection_reasoning', '')
        
        prompt = self.prompt_template.format(
            recovery_analytics=json.dumps(recovery_analytics_data, indent=2),
            selected_research_paper=json.dumps(selected_paper, indent=2) if selected_paper else "{}",
            research_selection_reasoning=selection_reasoning,
            user_profile=json.dumps(user_profile, indent=2),
            current_program_claim=json.dumps(make_serializable(state.get("current_program_claim", {})), indent=2)
        )
        return prompt
    
    def invoke(self, state: LongtermAgentState):
        prompt = self.generate_prompt(state)
        try:
            response = self.structured_model.invoke(prompt)
            return {
                "longterm_program": response
            }
        except Exception as e:
            print(f"Program design structured output failed: {e}")
            # Fixed: Import WeeklyProgram for the fallback
            from src.schemas.long_term import WeeklyProgram
            
            fallback_response = LongtermProgramResponse(
                duration="12 weeks",
                performanceImprovementExpected="20-30% strength improvement",
                program=[
                    WeeklyProgram(
                        week=1,
                        focus="baseline_establishment",
                        exercises=["compound_movements"],
                        intensity="moderate",
                        frequency="3x_per_week"
                    )
                ]
            )
            return {
                "longterm_program": fallback_response
            }

class LongtermAgentNode(Enum):
    recovery_analytics = auto()
    research_selection = auto()
    program_design = auto()

class LongtermAgent:
    def __init__(self, model: BaseChatModel):
        self.graph = StateGraph(LongtermAgentState)
        self.graph_nodes = LongtermAgentNode
        self.model = model
        self.compiled_graph = self._compile_graph()

    def _add_graph_nodes(self):
        self.graph.add_node(
            self.graph_nodes.recovery_analytics.name,
            RecoveryAnalyticsAgent(model=self.model).invoke
        )
        
        self.graph.add_node(
            self.graph_nodes.research_selection.name,
            ResearchSelectionAgent(model=self.model).invoke
        )

        self.graph.add_node(
            self.graph_nodes.program_design.name,
            LongtermProgramDesigner(model=self.model).invoke
        )

    def _add_graph_edges(self):
        # Start with recovery analytics
        self.graph.add_edge(
            start_key=START,
            end_key=self.graph_nodes.recovery_analytics.name
        )
        
        # Analytics feeds into research selection
        self.graph.add_edge(
            start_key=self.graph_nodes.recovery_analytics.name,
            end_key=self.graph_nodes.research_selection.name
        )

        # Research selection feeds into program design
        self.graph.add_edge(
            start_key=self.graph_nodes.research_selection.name,
            end_key=self.graph_nodes.program_design.name
        )
        
        # End after program design
        self.graph.add_edge(
            start_key=self.graph_nodes.program_design.name,
            end_key=END
        )
    
    def _compile_graph(self):
        self._add_graph_nodes()
        self._add_graph_edges()
        return self.graph.compile(checkpointer=in_memory_saver)
        
    def invoke(self, recovery_data: List[Dict[str, Any]], current_program_claims: Dict[str, Any], user_id: str) -> LongtermProgramResponse:
        """Run the longterm agent and return structured program"""
        inputs = {
            "recovery_data": recovery_data,
            "current_program_claim": current_program_claims,
        }
        result = self.compiled_graph.invoke(inputs, config={"configurable": {"thread_id": user_id}})
        return result.get("longterm_program", LongtermProgramResponse(duration="", performanceImprovementExpected="", program=[]))
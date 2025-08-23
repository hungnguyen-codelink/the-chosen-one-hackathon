from typing import List, Dict, Any, Tuple, Annotated
import os
import json
from datetime import datetime, timedelta
from enum import Enum, auto

from langchain_core.runnables import Runnable
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from langchain_core.prompts import PromptTemplate
from langchain_core.language_models.chat_models import BaseChatModel
from langgraph.graph import END, START, StateGraph, MessagesState
from langgraph.checkpoint.memory import InMemorySaver
from pydantic import Field, BaseModel
from src.core.prompts.daily_agent import daily_analysis_prompt, daily_suggestion_prompt, daily_prediction_prompt
from src.core.settings import settings
from src.schemas.daily_training import DailyTrainingSuggestionResponse, DailyAgentSuggestion, DailyTrainingPredictionResponse, DailyTrainingPrediction
from src.core.tools.daily_agent import load_daily_training_research, format_research_for_daily_prompt, extract_user_characteristics_from_logs

os.environ["OPENAI_API_KEY"] = settings.OPENAI_API_KEY
in_memory_saver = InMemorySaver()

class DailyAgentState(MessagesState):
    # Input data - new structure
    messages: Annotated[List[BaseMessage], add_messages]
    current_form: Dict[str, Any] = Field(default_factory=dict)  # Today's training input
    latest_training: Dict[str, Any] = Field(default_factory=dict)  # Previous training session
    user_profile: Dict[str, Any] = Field(default_factory=dict)
    
    # Research integration
    paper_id: str = Field(default="1")
    matched_research_papers: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Analysis results
    training_analysis: str = ""
    daily_suggestions: List[DailyTrainingSuggestionResponse] = Field(default_factory=list)
    daily_predictions: DailyTrainingPredictionResponse = Field(default=None)


class TrainingAnalysis(Runnable):
    def __init__(self, model: BaseChatModel):
        self.model = model
        self.prompt_template = PromptTemplate.from_template(daily_analysis_prompt)

    def generate_prompt(self, state: DailyAgentState) -> str:
        # Create training context from current form and latest training
        training_context = []
        if state["latest_training"]:
            training_context.append(state["latest_training"])
        if state["current_form"]:
            training_context.append(state["current_form"])
            
        # Extract user characteristics from available training data
        user_characteristics = extract_user_characteristics_from_logs(training_context)
        
        # Match research
        research_db = load_daily_training_research(state["paper_id"])
        research_findings = format_research_for_daily_prompt(research_db)
        
        # Store matched research in state
        state["matched_research_papers"] = research_db
        
        prompt = self.prompt_template.format(
            current_form=json.dumps(state["current_form"], indent=2),
            latest_training=json.dumps(state["latest_training"], indent=2),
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
        current_paper = load_daily_training_research(state["paper_id"])
        research_findings = format_research_for_daily_prompt(current_paper)
        
        prompt = self.prompt_template.format(
            training_analysis=state.get("training_analysis", "No analysis available"),
            current_form=json.dumps(state["current_form"], indent=2),
            latest_training=json.dumps(state["latest_training"], indent=2),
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
            # Create a basic response structure using current form date
            current_date = state["current_form"].get("date", datetime.now().strftime("%Y-%m-%d"))
            fallback_response = DailyTrainingSuggestionResponse(
                date=current_date,
                claims=[
                    DailyAgentSuggestion(
                        type="intensity",
                        modified_value="Reduce by 10%",
                        reasoning="General precautionary adjustment based on analysis",
                        reference="Training analysis recommendations"
                    )
                ]
            )
            return {
                "daily_suggestions": fallback_response
            }

class DailyPredictionAgent(Runnable):
    def __init__(self, model: BaseChatModel):
        self.model = model
        self.prompt_template = PromptTemplate.from_template(daily_prediction_prompt)
        self.structured_model = self.model.with_structured_output(DailyTrainingPredictionResponse)

    def generate_prompt(self, state: DailyAgentState) -> str:
        # Format research findings
        current_paper = load_daily_training_research(state["paper_id"])
        research_findings = format_research_for_daily_prompt(current_paper)
        
        prompt = self.prompt_template.format(
            training_analysis=state.get("training_analysis", "No analysis available"),
            current_form=json.dumps(state["current_form"], indent=2),
            latest_training=json.dumps(state["latest_training"], indent=2),
            research_findings=research_findings
        )
        return prompt
    
    def invoke(self, state: DailyAgentState):
        prompt = self.generate_prompt(state)
        try:
            response = self.structured_model.invoke(prompt)
            return {
                "daily_predictions": response
            }
        except Exception as e:
            # Fallback if structured output fails
            print(f"Prediction structured output failed: {e}")
            # Create a basic prediction response using next day's date
            current_date = state["current_form"].get("date", datetime.now().strftime("%Y-%m-%d"))
            try:
                next_date = (datetime.strptime(current_date, "%Y-%m-%d") + timedelta(days=1)).strftime("%Y-%m-%d")
            except:
                next_date = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
                
            fallback_response = DailyTrainingPredictionResponse(
                date=next_date,
                predictions=[
                    DailyTrainingPrediction(
                        type="exercise",
                        prediction="Continue with current exercise routine"
                    ),
                    DailyTrainingPrediction(
                        type="intensity",
                        prediction="Maintain moderate intensity based on recent performance"
                    ),
                    DailyTrainingPrediction(
                        type="duration",
                        prediction="45-60 minutes recommended"
                    ),
                    DailyTrainingPrediction(
                        type="rest_time",
                        prediction="60-90 seconds between sets"
                    )
                ]
            )
            return {
                "daily_predictions": fallback_response
            }

class DailyAgentNode(Enum):
    training_analysis = auto()
    daily_suggestions = auto()
    daily_predictions = auto()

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

        self.graph.add_node(
            self.graph_nodes.daily_predictions.name,
            DailyPredictionAgent(model=self.model).invoke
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

        self.graph.add_edge(
            start_key=self.graph_nodes.training_analysis.name,
            end_key=self.graph_nodes.daily_predictions.name
        )
        
        # End after suggestions
        self.graph.add_edge(
            start_key=self.graph_nodes.daily_suggestions.name,
            end_key=END
        )

        self.graph.add_edge(
            start_key=self.graph_nodes.daily_predictions.name,
            end_key=END
        )
    
    def _compile_graph(self):
        self._add_graph_nodes()
        self._add_graph_edges()
        return self.graph.compile(checkpointer=in_memory_saver)
        
    def invoke(self, training_data: Dict[str, Any], paper_id: str, user_id: str) -> Tuple[DailyTrainingSuggestionResponse, DailyTrainingPredictionResponse]:
        """Run the daily agent and return structured suggestions"""
        inputs = {
            "current_form": training_data.get("current_form", {}),
            "latest_training": training_data.get("latest_training", {}),
            "paper_id": paper_id, 
        }
        result = self.compiled_graph.invoke(inputs, config={"configurable": {"thread_id": user_id}})
        return result.get("daily_suggestions", DailyTrainingSuggestionResponse(date="", claims=[])), result.get("daily_predictions", DailyTrainingPredictionResponse(date="", predictions=[]))
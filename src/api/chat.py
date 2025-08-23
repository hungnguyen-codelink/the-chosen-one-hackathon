from fastapi import APIRouter, Depends
from datetime import datetime, timedelta

from src.core.dependencies import get_daily_agent, get_longterm_agent
from src.schemas.chat import DailyTrainingSuggestionRequest
from src.schemas.daily_training import DailyTrainingSuggestionAndPredictionResponse
from src.core.daily_agent import DailyAgent
from src.core.long_term_agent import LongtermAgent
from src.schemas.chat import LongtermProgramRequest
from src.schemas.long_term import LongtermProgramResponse

router = APIRouter()


@router.post("/daily-training-suggestion")
def daily_training_suggestion(
    request: DailyTrainingSuggestionRequest,
    daily_agent: DailyAgent = Depends(get_daily_agent),
):
    # Convert currentForm (TrainingEntry) to training log format
    current_form_log = {
        "date": request.latestTraining.date,
        "injury_status": request.currentForm.injury_status,
        "recovery_status": request.currentForm.recovery_status
    }
    
    # Prepare training data - currentForm is today's logs, latestTraining is previous session
    training_data = {
        "current_form": current_form_log,
        "latest_training": request.latestTraining.model_dump() if request.latestTraining else None
    }

    response = daily_agent.invoke(training_data, paper_id=request.paper_id, user_id=request.user_id)
    return DailyTrainingSuggestionAndPredictionResponse(
        paper_id=request.paper_id,
        daily_suggestions=response[0],
        daily_predictions=response[1]
    )

@router.post("/longterm-program-design")
def longterm_program_design(
    request: LongtermProgramRequest,
    longterm_agent: LongtermAgent = Depends(get_longterm_agent),
):
    response = longterm_agent.invoke(request.recovery_data, request.current_program_claims, request.user_id)
    return response
from fastapi import APIRouter, Depends
from datetime import datetime, timedelta

from src.core.dependencies import get_daily_agent
from src.schemas.chat import DailyTrainingSuggestionRequest
from src.schemas.daily_training import DailyTrainingSuggestionAndPredictionResponse
from src.core.graph import DailyAgent

router = APIRouter()


@router.post("/daily-training-suggestion")
def daily_training_suggestion(
    request: DailyTrainingSuggestionRequest,
    daily_agent: DailyAgent = Depends(get_daily_agent),
):
    # Convert currentForm (TrainingEntry) to training log format
    current_form_log = {
        "date": request.latestTraining.date,
        "training_status": request.currentForm.training_status.value,
        "injury_status": request.currentForm.injury_status,
        "recovery_status": request.currentForm.recovery_status
    }
    
    # Prepare training data - currentForm is today's logs, latestTraining is previous session
    training_data = {
        "current_form": current_form_log,
        "latest_training": request.latestTraining.model_dump() if request.latestTraining else None
    }

    response = daily_agent.invoke(training_data, paper_index=0, user_id=request.user_id)
    return DailyTrainingSuggestionAndPredictionResponse(
        paper_id=0,
        daily_suggestions=response[0],
        daily_predictions=response[1]
    )


@router.post("/daily-training-prediction")
def daily_training_prediction():
    pass
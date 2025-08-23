from fastapi import APIRouter, Depends
from datetime import datetime, timedelta

from src.core.tools.daily_agent import get_user_training_logs
from src.core.dependencies import get_daily_agent
from src.schemas.chat import DailyTrainingSuggestionRequest
from src.schemas.daily_training import DailyTrainingSuggestionResponse
from src.core.graph import DailyAgent

router = APIRouter()


@router.post("/daily-training-suggestion", response_model=DailyTrainingSuggestionResponse)
def daily_training_suggestion(
    request: DailyTrainingSuggestionRequest,
    daily_agent: DailyAgent = Depends(get_daily_agent),
) -> DailyTrainingSuggestionResponse:
    to_date = datetime.strptime(request.today_date, "%Y-%m-%d")
    from_date = to_date - timedelta(days=1)

    training_logs = get_user_training_logs(from_date, to_date)

    response = daily_agent.invoke(training_logs, paper_index=0)
    print(response)
    return response

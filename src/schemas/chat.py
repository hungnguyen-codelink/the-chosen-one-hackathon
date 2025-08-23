from pydantic import BaseModel


class DailyTrainingSuggestionRequest(BaseModel):
    user_id: str
    today_date: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "507238",
                "today_date": "2025-08-21",
            }
        }
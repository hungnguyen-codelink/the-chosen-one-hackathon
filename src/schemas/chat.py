from pydantic import BaseModel
from typing import Optional
from enum import Enum

class EnumTrainingStatus(str, Enum):
    PERFORMANCE_INCREASED = "PERFORMANCE_INCREASED"
    PERFORMANCE_DECREASED = "PERFORMANCE_DECREASED"
    PERFORMANCE_NEUTRAL = "PERFORMANCE_NEUTRAL"

class TrainingEntry(BaseModel):
    training_status: EnumTrainingStatus
    injury_status: Optional[str] = None
    recovery_status: Optional[str] = None

class IDailyTrainingLog(BaseModel):
    date: str
    restTime: Optional[int] = None  # in seconds
    exercise: Optional[str] = None
    intensity: Optional[int] = None  # RPE
    
    # Strength specific
    rep: Optional[int] = None
    set: Optional[int] = None
    
    # Endurance specific
    duration: Optional[int] = None  # in seconds
    distance: Optional[float] = None  # in kilometers
    pace: Optional[int] = None  # in seconds per kilometer
    cadence: Optional[int] = None  # in steps per minute
    lactaseThresholdPace: Optional[int] = None  # in seconds per kilometer
    aerobicDecoupling: Optional[float] = None  # in percent
    oneMinHRR: Optional[int] = None
    efficiencyFactor: Optional[float] = None

class DailyTrainingSuggestionRequest(BaseModel):
    user_id: str
    currentForm: TrainingEntry  # What user is typing
    latestTraining: Optional[IDailyTrainingLog] = None  # Most recent completed session

    class Config:
        json_schema_extra = {
            "example": {
                "currentForm": {
                    "training_status": "PERFORMANCE_INCREASED",
                    "injury_status": "No injuries",
                    "recovery_status": "Feeling good"
                },
                "latestTraining": {
                    "date": "2025-08-23",
                    "restTime": 120,
                    "exercise": "Easy Run",
                    "intensity": 5
                }
            }
        }
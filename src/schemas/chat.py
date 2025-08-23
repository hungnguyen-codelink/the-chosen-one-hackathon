from pydantic import BaseModel, Field
from typing import Optional, List
from enum import Enum

from .recovery import RecoveryDataByDate

class EnumTrainingStatus(str, Enum):
    PERFORMANCE_INCREASED = "PERFORMANCE_INCREASED"
    PERFORMANCE_DECREASED = "PERFORMANCE_DECREASED"
    PERFORMANCE_NEUTRAL = "PERFORMANCE_NEUTRAL"

class TrainingEntry(BaseModel):
    injury_status: Optional[List[str]] = None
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
    paper_id: str
    currentForm: TrainingEntry  # What user is typing
    latestTraining: Optional[IDailyTrainingLog] = None  # Most recent completed session

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "123",
                "paper_id": "1",
                "currentForm": {
                    "injury_status": ["No injuries"],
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

class ProgramClaim(BaseModel):
    duration: List[str] = Field(default_factory=list)
    exercises: List[str] = Field(default_factory=list)
    periodization: List[str] = Field(default_factory=list)
    injury_prevention: List[str] = Field(default_factory=list)
    performance_improvement_expected: List[str] = Field(default_factory=list)

class LongtermProgramRequest(BaseModel):
    user_id: str
    recovery_data: List[RecoveryDataByDate]
    current_program_claims: ProgramClaim

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "123",
                "recovery_data": [{"date": "2025-08-23", "sleep_duration": 8, "rhr": 50, "hrv": 50, "soreness": ["legs"], "fatigue": 5, "source": "Smartwatch Data"}],
                "current_program_claims": {"duration": ["12 weeks"], "exercises": ["Running", "Strength Training"], "periodization": ["Linear"], "injury_prevention": ["No injuries"], "performance_improvement_expected": ["30%"]}
            }
        }

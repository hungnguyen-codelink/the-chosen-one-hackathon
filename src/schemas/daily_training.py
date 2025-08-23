from typing import List, Optional, Union

from pydantic import BaseModel, Field
from enum import Enum


class ExerciseLog(BaseModel):
    date: str = Field(description="The date of the training log")
    rest_time: Optional[int] = Field(None, description="Rest time in seconds")
    exercise: Optional[str] = None
    intensity: Optional[int] = Field(
        None, description="Rate of Perceived Exertion (RPE)"
    )

    # Strength-specific fields
    rep: Optional[int] = None
    set: Optional[int] = None

    # User status
    status: Optional[str] = None

    # Endurance-specific fields
    duration: Optional[int] = Field(None, description="Duration in seconds")
    distance: Optional[float] = Field(None, description="Distance in kilometers")
    pace: Optional[int] = Field(None, description="Pace in seconds per kilometer")
    cadence: Optional[int] = Field(None, description="Cadence in steps per minute")
    lactase_threshold_pace: Optional[int] = Field(
        None, description="Lactate threshold pace in seconds per kilometer"
    )
    aerobic_decoupling: Optional[float] = Field(
        None, description="Aerobic decoupling in percent"
    )
    one_min_hrr: Optional[List[str]] = Field(
        None, description="One minute Heart Rate Recovery values"
    )
    efficiency_factor: Optional[List[str]] = None

    class Config:
        """
        Pydantic model configuration.
        `from_attributes = True` allows the model to be created from ORM objects.
        """

        from_attributes = True

class DailyTrainingType(str, Enum):
    EXERCISE = "exercise"
    DURATION = "duration"
    INTENSITY = "intensity"
    REST_TIME = "rest_time"

class DailyAgentSuggestion(BaseModel):
    type: str = Field(description="The type of the daily training")
    modified_value: Union[str, int] = Field(description="The modified value - format depends on type: str for exercise, int as string for duration/rest_time, LOW/MODERATE/HIGH for intensity")
    reasoning: str = Field(description="The reasoning for the suggestion")
    reference: str = Field(description="The reference for the suggestion from the research paper")

    class Config:
        """
        Pydantic model configuration.
        `from_attributes = True` allows the model to be created from ORM objects.
        """

        from_attributes = True

class DailyTrainingSuggestionResponse(BaseModel):
    date: str = Field(description="The date of the training log")
    claims: List[DailyAgentSuggestion] = Field(description="The suggestions for the daily training")

    class Config:
        """
        Pydantic model configuration.
        `from_attributes = True` allows the model to be created from ORM objects.
        """

        from_attributes = True
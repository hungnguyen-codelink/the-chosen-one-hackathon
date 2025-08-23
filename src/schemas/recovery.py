from typing import List

from pydantic import BaseModel, Field


class RecoveryDataByDate(BaseModel):
    date: str = Field(description="The date of the recovery data")
    sleep_duration: float = Field(description="The sleep duration in hours")
    rhr: int = Field(description="The resting heart rate")
    hrv: int = Field(description="The heart rate variability")
    soreness: List[str] = Field(description="The soreness of the body")
    fatigue: int = Field(description="The fatigue level")
    source: str = Field(description="The source of the recovery data")


class RecoveryData(BaseModel):
    days: List[RecoveryDataByDate] = Field(
        description="The recovery data for the days", default_factory=list
    )

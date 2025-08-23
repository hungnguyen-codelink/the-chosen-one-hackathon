from typing import List, Literal, Optional

from pydantic import BaseModel, Field


class NumericalRange(BaseModel):
    """Represents a numerical range with a unit."""

    from_: float = Field(..., alias="from")
    to: float
    unit: str


class ParticipantBackground(BaseModel):
    """Describes the background of research participants."""

    gender: str
    age: NumericalRange
    height: NumericalRange
    weight: NumericalRange
    experience: Optional[NumericalRange] = None
    nationality: Optional[List[str]] = None


class ResearchMethodology(BaseModel):
    """Defines the methodology of the research."""

    sample_size: str = Field(..., alias="sampleSize")
    participant_background: ParticipantBackground = Field(
        ..., alias="participantBackground"
    )
    duration: Optional[NumericalRange] = None


class DailyClaim(BaseModel):
    """Claims related to daily training parameters."""

    rest_time: Optional[List[str]] = Field(None, alias="restTime")
    exercise: Optional[List[str]] = None

    # Strength specific
    rep: Optional[List[str]] = None
    set: Optional[List[str]] = None
    intensity: Optional[List[str]] = None

    # Endurance specific
    duration: Optional[List[str]] = None
    distance: Optional[List[str]] = None
    pace: Optional[List[str]] = None
    cadence: Optional[List[str]] = None
    lactase_threshold_pace: Optional[List[str]] = Field(
        None, alias="lactaseThresholdPace"
    )
    aerobic_decoupling: Optional[List[str]] = Field(
        None,
        alias="aerobicDecoupling",
        description="How much HR rises relative to pace.",
    )
    one_min_hrr: Optional[List[str]] = Field(
        None,
        alias="oneMinHRR",
        description="Drop in HR during the first minute after stopping.",
    )
    efficiency_factor: Optional[List[str]] = Field(
        None, alias="efficiencyFactor", description="Average Pace / Average Heart Rate"
    )


class RecoveryClaim(BaseModel):
    """Claims related to recovery metrics."""

    sleep_duration: Optional[List[str]] = Field(None, alias="sleepDuration")
    rhr: Optional[List[str]] = Field(None, alias="RHR")
    hrv: Optional[List[str]] = Field(None, alias="HRV")
    soreness: Optional[List[str]] = None
    fatigue: Optional[List[str]] = None


class ProgramClaim(BaseModel):
    """Claims related to the overall training program structure."""

    duration: Optional[List[str]] = None
    exercises: Optional[List[str]] = None
    periodization: Optional[List[str]] = None
    injury_prevention: Optional[List[str]] = Field(None, alias="injuryPrevention")
    performance_improvement_expected: Optional[List[str]] = Field(
        None, alias="performanceImprovementExpected"
    )


class ResearchClaim(BaseModel):
    """
    A Pydantic schema for a research claim, encapsulating methodology,
    daily training, recovery, and program-level claims.
    """

    id: str
    name: str
    goal: Literal["strength", "endurance"]
    original_text: str = Field(..., alias="originalText")
    methodology: ResearchMethodology
    daily_claim: DailyClaim = Field(..., alias="dailyClaim")
    recovery_claim: RecoveryClaim = Field(..., alias="recoveryClaim")
    program_claim: ProgramClaim = Field(..., alias="programClaim")

    class Config:
        """Allow population by field name OR alias."""

        populate_by_name = True
        from_attributes = True

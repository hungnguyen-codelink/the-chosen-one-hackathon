from typing import List, Optional, Literal
from pydantic import BaseModel, Field

class LongtermAnalyticsResponse(BaseModel):
    """Response model for recovery analytics agent"""
    recovery_status: Literal["excellent", "good", "moderate", "poor", "overreached"] = Field(
        description="Overall recovery status assessment"
    )
    key_patterns: List[str] = Field(
        description="List of significant patterns observed in recovery data",
        max_items=5
    )
    training_readiness: Literal[
        "ready_for_progression", 
        "ready_with_modifications", 
        "maintenance_phase", 
        "deload_required"
    ] = Field(
        description="Training readiness recommendation"
    )
    recommended_approach: Literal[
        "aggressive_progression",
        "moderate_progression", 
        "conservative_progression",
        "progressive_return",
        "full_deload"
    ] = Field(
        description="Recommended training approach based on recovery analysis"
    )
    recovery_trends: Optional[List[str]] = Field(
        default=None,
        description="Trends in key recovery metrics (HRV, sleep, fatigue, etc.)"
    )
    risk_factors: Optional[List[str]] = Field(
        default=None,
        description="Identified risk factors for overtraining or injury"
    )
    
    class Config:
        extra = "forbid"

class ResearchSelectionResponse(BaseModel):
    """Response model for research selection agent"""
    paper_id: str = Field(
        description="ID of the selected research paper"
    )
    selection_reasoning: str = Field(
        description="Detailed explanation of why this research was selected, should be short and concise to fit in the prompt"
    )
    
    class Config:
        extra = "forbid"

class ResearchIntegration(BaseModel):
    """Research integration details"""
    paper_title: Optional[str] = Field(default=None, description="Title of the integrated research paper")
    key_findings: Optional[str] = Field(default=None, description="Key findings applied from the research")
    implementation: Optional[str] = Field(default=None, description="How the research was implemented in the program")
    evidence_level: Optional[str] = Field(default=None, description="Strength of evidence supporting the approach")
    
    class Config:
        extra = "forbid"

class WeeklyProgram(BaseModel):
    """Weekly program structure"""
    week: int = Field(description="Week number in the program")
    focus: str = Field(description="Primary training focus for the week")
    exercises: List[str] = Field(description="Exercise categories or specific exercises")
    intensity: str = Field(description="Training intensity guidelines")
    volume: Optional[str] = Field(default=None, description="Training volume parameters")
    frequency: Optional[str] = Field(default=None, description="Training frequency")
    rest_modifications: Optional[str] = Field(
        default=None, 
        description="Any rest period adjustments based on research"
    )
    monitoring_focus: Optional[List[str]] = Field(
        default=None,
        description="Key metrics to monitor during this week"
    )
    notes: Optional[str] = Field(
        default=None,
        description="Additional implementation notes"
    )
    
    class Config:
        extra = "forbid"

class LongtermProgramResponse(BaseModel):
    """Response model for complete long-term program"""
    performanceImprovementExpected: str = Field(
        description="Specific improvement targets with percentages"
    )
    duration: str = Field(
        description="Total program timeline (e.g., '12 weeks', '16 weeks')"
    )
    program: List[WeeklyProgram] = Field(
        description="Weekly program structure"
    )
    research_integration: Optional[ResearchIntegration] = Field(
        default=None,
        description="How specific research findings were integrated"
    )
    recovery_considerations: Optional[List[str]] = Field(
        default=None,
        description="Special considerations based on recovery analytics"
    )
    success_metrics: Optional[List[str]] = Field(
        default=None,
        description="Key metrics to track program success"
    )
    adaptation_triggers: Optional[List[str]] = Field(
        default=None,
        description="Conditions that would trigger program modifications"
    )

    class Config:
        extra = "forbid"
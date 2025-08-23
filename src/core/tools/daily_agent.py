import json
from typing import Any, Dict, List
from datetime import datetime
from typing import Union

from src.utils import get_research_papers_from_data

def load_daily_training_research(paper_index: int) -> List[Dict[str, Any]]:
    """Load research papers relevant to daily training suggestions"""
    # Get single research paper and wrap in list for consistency
    research_paper = get_research_papers_from_data(paper_index)
    return [research_paper]  # Return as list

def get_user_training_logs(from_date: Union[str, datetime], to_date: Union[str, datetime]) -> List[Dict[str, Any]]:
    datas = []
    # Convert to datetime if string, otherwise use as-is
    if isinstance(from_date, str):
        from_date = datetime.strptime(from_date, "%Y-%m-%d")
    if isinstance(to_date, str):
        to_date = datetime.strptime(to_date, "%Y-%m-%d")
    with open("long_runner_daily.json", "r") as f:
        data = json.load(f)

    for item in data:
        date = datetime.strptime(item["date"], "%Y-%m-%d")
        if date >= from_date and date <= to_date:
            datas.append(item)

    return datas

def extract_user_characteristics_from_logs(training_logs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Extract user characteristics from training logs for research matching"""
    if not training_logs:
        return {}
    
    # Analyze training patterns
    exercise_types = [log.get("exercise", "").lower() for log in training_logs]
    intensities = [log.get("intensity", 5) for log in training_logs]
    statuses = [log.get("status", "baseline") for log in training_logs]
    
    # Determine primary training goal
    goal = "endurance"  # Default based on running data
    if any("strength" in ex or "weight" in ex for ex in exercise_types):
        goal = "strength"
    
    # Determine current status
    current_status = "baseline"
    if any("injury" in status for status in statuses):
        current_status = "injured"
    
    avg_intensity = sum(intensities) / len(intensities) if intensities else 5
    
    return {
        "goal": goal,
        "avg_intensity": avg_intensity,
        "current_status": current_status,
        "exercise_types": exercise_types,
        "training_frequency": len(training_logs)
    }

def format_research_for_daily_prompt(research_papers: List[Dict]) -> str:
    """Format research papers for daily training prompts"""
    if not research_papers:
        return "No specific research papers found for this training profile."
    
    formatted_research = "RELEVANT RESEARCH FINDINGS:\n\n"
    
    for i, paper in enumerate(research_papers, 1):
        # Paper is already a dictionary, no need to parse JSON
        formatted_research += f"Study {i}: {paper.get('name', 'Unknown Study')}\n"
        formatted_research += f"Sample Size: {paper.get('sampleSize', 'N/A')}\n\n"
        
        # Add daily claims
        daily_claims = paper.get('dailyClaim', {})
        if daily_claims:
            formatted_research += "Daily Training Insights:\n"
            for claim_type, claims in daily_claims.items():
                if claims:
                    formatted_research += f"  {claim_type.title()}:\n"
                    for claim in claims[:2]:  # Limit to 2 claims per type
                        formatted_research += f"    - {claim}\n"
        
        # Add recovery claims  
        recovery_claims = paper.get('recoveryClaim', {})
        if recovery_claims:
            formatted_research += "Recovery Insights:\n"
            for claim_type, claims in recovery_claims.items():
                if claims:
                    formatted_research += f"  {claim_type.title()}:\n"
                    for claim in claims[:2]:
                        formatted_research += f"    - {claim}\n"
        
        formatted_research += "\n"
    
    return formatted_research
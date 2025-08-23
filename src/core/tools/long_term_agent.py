from typing import List, Dict, Any, Union
import json
from src.schemas.recovery import RecoveryDataByDate

def extract_user_characteristics_from_recovery_logs(recovery_logs: Union[List[Dict[str, Any]], List[RecoveryDataByDate]] = None) -> Dict[str, Any]:
    """Extract user characteristics from recovery logs for research matching"""
    if not recovery_logs:
        # Load default recovery data if none provided
        with open("recovery.mock.json", "r") as f:
            recovery_logs = json.load(f)
    
    if not recovery_logs:
        return {}
    
    # Helper function to get value from either dict or Pydantic model
    def get_value(log, key, default=None):
        if hasattr(log, key):  # Pydantic model
            return getattr(log, key, default)
        else:  # Dictionary
            return log.get(key, default)
    
    # Analyze recovery patterns - handle both dict keys and Pydantic field names
    sleep_durations = []
    rhr_values = []
    hrv_values = []
    fatigue_levels = []
    soreness_entries = []
    
    for log in recovery_logs:
        # Get values using consistent field names
        sleep_dur = get_value(log, "sleepDuration", 0)
        rhr = get_value(log, "RHR", 0)
        hrv = get_value(log, "HRV", 0)
        fatigue = get_value(log, "fatigue", 0)
        soreness = get_value(log, "soreness", [])
        
        sleep_durations.append(sleep_dur)
        rhr_values.append(rhr)
        hrv_values.append(hrv)
        fatigue_levels.append(fatigue)
        soreness_entries.append(soreness)
    
    # Calculate averages and patterns
    avg_sleep = sum(sleep_durations) / len(sleep_durations) if sleep_durations else 0
    avg_rhr = sum(rhr_values) / len(rhr_values) if rhr_values else 0
    avg_hrv = sum(hrv_values) / len(hrv_values) if hrv_values else 0
    avg_fatigue = sum(fatigue_levels) / len(fatigue_levels) if fatigue_levels else 0
    
    # Analyze soreness patterns
    all_soreness = [item for sublist in soreness_entries for item in sublist]
    common_soreness_areas = list(set(all_soreness))
    soreness_frequency = len([entry for entry in soreness_entries if entry]) / len(soreness_entries) if soreness_entries else 0
    
    # Determine recovery status
    recovery_status = "good"
    if avg_fatigue > 6 or avg_hrv < 45 or soreness_frequency > 0.5:
        recovery_status = "poor"
    elif avg_fatigue > 4 or avg_hrv < 55 or soreness_frequency > 0.3:
        recovery_status = "moderate"
    
    # Determine training readiness based on recent data (last 3 entries)
    recent_logs = recovery_logs[-3:] if len(recovery_logs) >= 3 else recovery_logs
    recent_fatigue_values = []
    recent_hrv_values = []
    
    for log in recent_logs:
        fatigue = get_value(log, "fatigue", 0)
        hrv = get_value(log, "HRV", 0)
        recent_fatigue_values.append(fatigue)
        recent_hrv_values.append(hrv)
    
    recent_fatigue = sum(recent_fatigue_values) / len(recent_fatigue_values) if recent_fatigue_values else 0
    recent_hrv = sum(recent_hrv_values) / len(recent_hrv_values) if recent_hrv_values else 0
    
    training_readiness = "ready"
    if recent_fatigue > 7 or recent_hrv < 40:
        training_readiness = "not_ready"
    elif recent_fatigue > 5 or recent_hrv < 50:
        training_readiness = "ready_with_modifications"
    
    # Analyze sleep quality
    sleep_quality = "good"
    if avg_sleep < 7:
        sleep_quality = "poor"
    elif avg_sleep < 7.5:
        sleep_quality = "moderate"
    
    return {
        "recovery_status": recovery_status,
        "training_readiness": training_readiness,
        "avg_sleep_duration": round(avg_sleep, 1),
        "sleep_quality": sleep_quality,
        "avg_resting_heart_rate": round(avg_rhr, 1),
        "avg_heart_rate_variability": round(avg_hrv, 1),
        "avg_fatigue_level": round(avg_fatigue, 1),
        "common_soreness_areas": common_soreness_areas,
        "soreness_frequency": round(soreness_frequency, 2),
        "data_points": len(recovery_logs),
        "current_trend": "improving" if len(recovery_logs) >= 2 and get_value(recovery_logs[-1], "fatigue", 0) < get_value(recovery_logs[-2], "fatigue", 0) else "stable"
    }

def load_research_database() -> List[Dict[str, Any]]:
    """Load available research papers for selection"""
    # This would typically load from a database or file
    # For now, returning the example research paper structure
    with open("research.mock.json", "r") as f:
        data = json.load(f)
    program_claims = {paper["id"]: paper["programClaim"] for paper in data}

    return program_claims

def format_research_for_selection(research_database: List[Dict[str, Any]]) -> str:
    """Format research papers for the selection prompt"""
    formatted_papers = []
    for paper_id, program_claim in research_database.items():
        formatted_papers.append(f"ID: {paper_id}\n")
        formatted_papers.append(f"Program Claim: {program_claim}\n")
    return "\n" + "="*80 + "\n".join(formatted_papers) + "\n" + "="*80

if __name__ == "__main__":
    research_database = load_research_database()
    print(format_research_for_selection(research_database))
from langchain_core.tools import tool
from langchain_core.runnables import RunnableConfig
from src.schemas.recovery import RecoveryData
from src.examples import get_example_recovery_plan, get_available_users

@tool
def get_research_papers(query: str) -> str:
    """Get research papers from the web"""
    return "Research papers"

@tool
def get_current_plan(query: str) -> str:
    """Get current recovery plan"""
    return "Current recovery plan"

@tool
def get_recovery_plan(number_of_days: int, config: RunnableConfig) -> RecoveryData:
    """Get recovery information from the web based on number of days"""
    user_id = config.get("user_id", None)
    return get_example_recovery_plan(number_of_days, user_id=user_id)

@tool
def list_available_users() -> str:
    """Get list of available users with custom recovery plans"""
    users = get_available_users()
    user_descriptions = {
        "athlete_john": "Professional athlete with fast recovery patterns",
        "senior_mary": "Elderly person with slower, more careful recovery",
        "worker_bob": "Construction worker with variable recovery due to physical work demands",
        "student_lisa": "Young person with inconsistent rest patterns due to academic stress"
    }
    
    result = "Available users with custom recovery plans:\n"
    for user in users:
        description = user_descriptions.get(user, "No description available")
        result += f"- {user}: {description}\n"
    
    return result
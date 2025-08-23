from langchain_core.tools import tool


@tool
def transfer_to_long_term_agent():
    """Transfer to long term agent for long term tasks and general discussions"""
    return "Transferring to long term agent"

@tool
def transfer_to_daily_suggestion_agent():
    """Transfer to daily suggestion agent for daily tasks and suggestions"""
    return "Transferring to daily suggestion agent"
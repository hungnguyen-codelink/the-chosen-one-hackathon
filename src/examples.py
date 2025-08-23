"""
Example recovery plan data for different scenarios, durations, and users
"""

from typing import Dict, Optional

from src.schemas.recovery import (RecoveryData, RecoveryDataByDay,
                                  RecoveryStatus)

# Example 1: Short-term recovery (3 days) - typical minor injury
RECOVERY_PLAN_3_DAYS = RecoveryData(
    days=[
        RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
        RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=3, status=RecoveryStatus.RECOVERED),
    ]
)

# Example 2: Medium-term recovery (7 days) - moderate injury/illness
RECOVERY_PLAN_7_DAYS = RecoveryData(
    days=[
        RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
        RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_REST_ENOUGH),
        RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=4, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=5, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=6, status=RecoveryStatus.RECOVERED),
        RecoveryDataByDay(index=7, status=RecoveryStatus.RECOVERED),
    ]
)

# Example 3: Long-term recovery (14 days) - major injury/surgery
RECOVERY_PLAN_14_DAYS = RecoveryData(
    days=[
        RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
        RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_REST_ENOUGH),
        RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_REST_ENOUGH),
        RecoveryDataByDay(index=4, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=5, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=6, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=7, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=8, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=9, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=10, status=RecoveryStatus.RECOVERED),
        RecoveryDataByDay(index=11, status=RecoveryStatus.RECOVERED),
        RecoveryDataByDay(index=12, status=RecoveryStatus.RECOVERED),
        RecoveryDataByDay(index=13, status=RecoveryStatus.RECOVERED),
        RecoveryDataByDay(index=14, status=RecoveryStatus.RECOVERED),
    ]
)

# Example 4: Setback recovery (10 days) - recovery with complications
RECOVERY_PLAN_SETBACK = RecoveryData(
    days=[
        RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
        RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=4, status=RecoveryStatus.RECOVERED),
        RecoveryDataByDay(index=5, status=RecoveryStatus.RECOVERED),
        RecoveryDataByDay(index=6, status=RecoveryStatus.NOT_RECOVERED),  # Setback
        RecoveryDataByDay(index=7, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=8, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=9, status=RecoveryStatus.RECOVERED),
        RecoveryDataByDay(index=10, status=RecoveryStatus.RECOVERED),
    ]
)

# Example 5: Gradual recovery (5 days) - steady progression
RECOVERY_PLAN_GRADUAL = RecoveryData(
    days=[
        RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
        RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_REST_ENOUGH),
        RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=4, status=RecoveryStatus.NOT_RECOVERED),
        RecoveryDataByDay(index=5, status=RecoveryStatus.RECOVERED),
    ]
)

# Dictionary mapping common day counts to example plans
EXAMPLE_RECOVERY_PLANS = {
    3: RECOVERY_PLAN_3_DAYS,
    5: RECOVERY_PLAN_GRADUAL,
    7: RECOVERY_PLAN_7_DAYS,
    10: RECOVERY_PLAN_SETBACK,
    14: RECOVERY_PLAN_14_DAYS,
}

# ==================== USER-SPECIFIC RECOVERY PLANS ====================

# User 1: "athlete_john" - Professional athlete with fast recovery
USER_ATHLETE_PLANS = {
    3: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=2, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=3, status=RecoveryStatus.RECOVERED),
        ]
    ),
    7: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=4, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=5, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=6, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=7, status=RecoveryStatus.RECOVERED),
        ]
    ),
    14: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=4, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=5, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=6, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=7, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=8, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=9, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=10, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=11, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=12, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=13, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=14, status=RecoveryStatus.RECOVERED),
        ]
    ),
}

# User 2: "senior_mary" - Elderly person with slower recovery
USER_SENIOR_PLANS = {
    3: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_RECOVERED),
        ]
    ),
    7: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=4, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=5, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=6, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=7, status=RecoveryStatus.RECOVERED),
        ]
    ),
    14: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=4, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=5, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=6, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=7, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=8, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=9, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=10, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=11, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=12, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=13, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=14, status=RecoveryStatus.RECOVERED),
        ]
    ),
}

# User 3: "worker_bob" - Construction worker with variable recovery patterns
USER_WORKER_PLANS = {
    3: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_RECOVERED),
        ]
    ),
    7: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=4, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(
                index=5, status=RecoveryStatus.NOT_RECOVERED
            ),  # Back to work too early
            RecoveryDataByDay(index=6, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=7, status=RecoveryStatus.RECOVERED),
        ]
    ),
    14: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=4, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=5, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=6, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=7, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(
                index=8, status=RecoveryStatus.NOT_RECOVERED
            ),  # Setback from physical work
            RecoveryDataByDay(index=9, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=10, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=11, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=12, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=13, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=14, status=RecoveryStatus.RECOVERED),
        ]
    ),
}

# User 4: "student_lisa" - Young person with inconsistent rest patterns
USER_STUDENT_PLANS = {
    3: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(
                index=2, status=RecoveryStatus.NOT_REST_ENOUGH
            ),  # Staying up late studying
            RecoveryDataByDay(index=3, status=RecoveryStatus.RECOVERED),
        ]
    ),
    7: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(
                index=2, status=RecoveryStatus.NOT_REST_ENOUGH
            ),  # Poor sleep habits
            RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=4, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=5, status=RecoveryStatus.RECOVERED),  # Weekend rest
            RecoveryDataByDay(index=6, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(
                index=7, status=RecoveryStatus.NOT_REST_ENOUGH
            ),  # Back to poor habits
        ]
    ),
    14: RecoveryData(
        days=[
            RecoveryDataByDay(index=1, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=2, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=3, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=4, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=5, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=6, status=RecoveryStatus.RECOVERED),  # Weekend
            RecoveryDataByDay(index=7, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(
                index=8, status=RecoveryStatus.NOT_REST_ENOUGH
            ),  # Exam week stress
            RecoveryDataByDay(index=9, status=RecoveryStatus.NOT_REST_ENOUGH),
            RecoveryDataByDay(index=10, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=11, status=RecoveryStatus.NOT_RECOVERED),
            RecoveryDataByDay(index=12, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=13, status=RecoveryStatus.RECOVERED),
            RecoveryDataByDay(index=14, status=RecoveryStatus.RECOVERED),
        ]
    ),
}

# User profiles mapping
USER_RECOVERY_PLANS: Dict[str, Dict[int, RecoveryData]] = {
    "athlete_john": USER_ATHLETE_PLANS,
    "senior_mary": USER_SENIOR_PLANS,
    "worker_bob": USER_WORKER_PLANS,
    "student_lisa": USER_STUDENT_PLANS,
}


def get_example_recovery_plan(days: int, user_id: Optional[str] = None) -> RecoveryData:
    """
    Get an example recovery plan for the specified number of days and user.
    If no exact match, returns the closest available example.

    Args:
        days: Number of days for the recovery plan
        user_id: Optional user identifier to get user-specific plans

    Returns:
        RecoveryData object with the recovery plan
    """
    # Choose the appropriate plan set
    if user_id and user_id in USER_RECOVERY_PLANS:
        available_plans = USER_RECOVERY_PLANS[user_id]
    else:
        # Fallback to default plans
        available_plans = EXAMPLE_RECOVERY_PLANS

    # Try exact match first
    if days in available_plans:
        return available_plans[days]

    # Find closest example
    available_days = list(available_plans.keys())
    if not available_days:
        # Fallback to default if no plans available
        available_plans = EXAMPLE_RECOVERY_PLANS
        available_days = list(available_plans.keys())

    closest_days = min(available_days, key=lambda x: abs(x - days))
    base_plan = available_plans[closest_days]

    if days > closest_days:
        # Extend the plan by repeating the last status
        extended_days = list(base_plan.days)
        last_status = base_plan.days[-1].status

        for i in range(closest_days + 1, days + 1):
            extended_days.append(RecoveryDataByDay(index=i, status=last_status))

        return RecoveryData(days=extended_days)

    elif days < closest_days:
        # Truncate the plan
        truncated_days = base_plan.days[:days]
        return RecoveryData(days=truncated_days)

    return base_plan


def get_available_users() -> list[str]:
    """Get list of available user IDs with custom recovery plans"""
    return list(USER_RECOVERY_PLANS.keys())

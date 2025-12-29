# Defines allowed stage transitions for applications

VALID_TRANSITIONS = {
    "Applied": ["Screening", "Rejected"],
    "Screening": ["Interview", "Rejected"],
    "Interview": ["Offer", "Rejected"],
    "Offer": ["Hired", "Rejected"],
    "Hired": [],
    "Rejected": []
}

def validate_stage_transition(current_stage: str, next_stage: str):
    """
    Validates if an application can move from current_stage to next_stage.
    Raises ValueError if the transition is invalid.
    """
    allowed = VALID_TRANSITIONS.get(current_stage, [])
    if next_stage not in allowed:
        raise ValueError(
            f"Invalid transition from {current_stage} to {next_stage}"
        )

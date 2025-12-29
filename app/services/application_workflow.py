VALID_TRANSITIONS = {
    "Applied": ["Screening", "Rejected"],
    "Screening": ["Interview", "Rejected"],
    "Interview": ["Offer", "Rejected"],
    "Offer": ["Hired", "Rejected"],
    "Hired": [],
    "Rejected": []
}

def validate_stage_transition(current, next_stage):
    if next_stage not in VALID_TRANSITIONS[current]:
        raise ValueError("Invalid stage transition")

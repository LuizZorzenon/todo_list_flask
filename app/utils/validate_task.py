VALID_STATUS = ["pending", "done", "in_progress"]
VALID_PRIORITY = ["high", "medium", "low"]


def validate_task(data: dict):
    if not data.get("title"):
        return "title is required"
    if not data.get("status"):
        return "status is required"
    if not data.get("priority"):
        return "priority is required"
    if "status" in data and data["status"] not in VALID_STATUS:
        return f"Must be one of the {VALID_STATUS}"
    if "priority" in data and data["priority"] not in VALID_PRIORITY:
        return f"Must be one of the {VALID_PRIORITY}"
    return None

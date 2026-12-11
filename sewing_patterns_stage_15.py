# === Stage 15: Смена статуса ===
# Project: SewingPatterns
status_transitions = {
    "draft": {"in_progress", "archived"},
    "in_progress": {"completed", "archived"},
    "completed": {"archived"},
    "archived": set(),
}

allowed_reasons = {
    "completed": ["built", "published", "verified"],
    "archived": ["not_needed", "replaced", "error_found"],
    "in_progress": ["blocked", "abandoned"],
}


def is_transition_allowed(pattern, new_status):
    if pattern.status not in status_transitions:
        return False
    if new_status not in status_transitions[pattern.status]:
        return False
    return True


def get_allowed_reasons(pattern, new_status):
    return allowed_reasons.get(new_status, [])


class Pattern:
    def __init__(self, name, type, size, difficulty, status="draft"):
        self.name = name
        self.type = type
        self.size = size
        self.difficulty = difficulty
        self.status = status
        self.history = []


def change_status(pattern, new_status, reason):
    old_status = pattern.status
    if not is_transition_allowed(pattern, new_status):
        raise ValueError(
            f"Переход из статуса {old_status!r} в статус {new_status!r} не допустим"
        )
    if reason not in get_allowed_reasons(pattern, new_status):
        raise ValueError(
            f"Причина {reason!r} не допустима для перехода в статус {new_status!r}. "
            f"Допустимые причины: {get_allowed_reasons(pattern, new_status)}"
        )
    pattern.status = new_status
    pattern.history.append({"from": old_status, "to": new_status, "reason": reason})
    return pattern.status

# === Stage 14: Статусы записей ===
# Project: SewingPatterns
from enum import Enum


class PatternLifecycleStatus(Enum):
    DRAFT = "Черновик"
    READY = "Готово"
    IN_PROGRESS = "В работе"
    PUBLISHED = "Опубликовано"
    ARCHIVED = "Архив"
    RETIRED = "Удалено"


_TRANSITIONS = {
    PatternLifecycleStatus.DRAFT: {
        PatternLifecycleStatus.READY,
        PatternLifecycleStatus.IN_PROGRESS,
        PatternLifecycleStatus.ARCHIVED,
    },
    PatternLifecycleStatus.READY: {
        PatternLifecycleStatus.PUBLISHED,
        PatternLifecycleStatus.ARCHIVED,
    },
    PatternLifecycleStatus.IN_PROGRESS: {
        PatternLifecycleStatus.READY,
        PatternLifecycleStatus.DRAFT,
        PatternLifecycleStatus.ARCHIVED,
    },
    PatternLifecycleStatus.PUBLISHED: {
        PatternLifecycleStatus.ARCHIVED,
        PatternLifecycleStatus.IN_PROGRESS,
    },
    PatternLifecycleStatus.ARCHIVED: {
        PatternLifecycleStatus.DRAFT,
    },
    PatternLifecycleStatus.RETIRED: set(),
}


def can_transition(current, target):
    if not isinstance(current, PatternLifecycleStatus) or not isinstance(
        target, PatternLifecycleStatus
    ):
        return False
    return target in _TRANSITIONS.get(current, set())


def valid_targets(current):
    return sorted(_TRANSITIONS.get(current, set()), key=lambda s: s.name)


class Pattern:
    def __init__(self, name, kind, size, complexity, status=PatternLifecycleStatus.DRAFT):
        self.name = name
        self.kind = kind
        self.size = size
        self.complexity = complexity
        self.status = status

    def transition_to(self, target):
        if can_transition(self.status, target):
            self.status = target
            return True
        return False

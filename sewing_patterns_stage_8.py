# === Stage 8: Сортировка записей ===
# Project: SewingPatterns
import datetime


class Pattern:
    def __init__(self, name, kind, size, difficulty, created=None):
        self.name = name
        self.kind = kind
        self.size = size
        self.difficulty = difficulty
        self.created = created or datetime.datetime.now()

    def sort_key(self, by_created=False, reverse=False):
        if by_created:
            return self.created
        return self.name
    return self.sort_key(reverse=reverse)


def sort_patterns(patterns, by_created=False, reverse=False):
    return sorted(patterns, key=sort_key, reverse=reverse)

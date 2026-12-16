# === Stage 17: Общая сводка ===
# Project: SewingPatterns
import collections
from datetime import datetime


class PatternSummary:

    def __init__(self, patterns):
        self.patterns = list(patterns)

    def total(self):
        return len(self.patterns)

    def by_type(self):
        return collections.Counter(pattern.type for pattern in self.patterns)

    def latest(self, limit=5):
        return sorted(self.patterns, key=lambda p: p.created_at, reverse=True)[:limit]

    def summary(self):
        types = self.by_type()
        total = self.total()
        rows = ", ".join(f"{name}={count}" for name, count in types.most_common())
        return (
            f"Выкроек: {total}. Типы: {rows}. Свежие: "
            + ", ".join(f"{p.name} ({p.created_at:%Y-%m-%d})" for p in self.latest())
        )


class Pattern:

    def __init__(self, name, ptype, size, difficulty, created_at):
        self.name = name
        self.type = ptype
        self.size = size
        self.difficulty = difficulty
        self.created_at = created_at

    def __repr__(self):
        return f"Pattern({self.name!r}, {self.type!r})"


if __name__ == "__main__":
    sample = [
        Pattern("Платье", "основа", "M", "средняя", datetime(2024, 6, 1)),
        Pattern("Блузка", "основа", "S", "легкая", datetime(2024, 5, 15)),
        Pattern("Юбка", "дополнительная", "L", "средняя", datetime(2024, 7, 1)),
        Pattern("Платье", "основа", "M", "средняя", datetime(2024, 7, 10)),
        Pattern("Костюм", "комплект", "M", "сложная", datetime(2024, 7, 20)),
    ]
    print(PatternSummary(sample).summary())

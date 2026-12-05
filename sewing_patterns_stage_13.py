# === Stage 13: Массовое обновление ===
# Project: SewingPatterns
from typing import Callable, Dict, List, Optional, Tuple


class PatternUpdate:
    """Модуль массового обновления выбранных выкроек по условию."""

    def __init__(self, patterns: List[dict]):
        self.patterns = patterns

    def select(self, predicate: Callable[[dict], bool]) -> List[dict]:
        return [p for p in self.patterns if predicate(p)]

    def preview(self, predicate: Callable[[dict], bool], changes: Callable[[dict], dict]) -> List[Tuple[dict, dict]]:
        selected = self.select(predicate)
        return [(p, changes(p)) for p in selected]

    def apply(self, predicate: Callable[[dict], bool], changes: Callable[[dict], dict]) -> int:
        selected = self.select(predicate)
        for pattern in selected:
            pattern.update(changes(pattern))
        return len(selected)


if __name__ == "__main__":
    data = [
        {"name": "Джинсы", "type": "Одежда", "size": "M", "difficulty": 3},
        {"name": "Платье", "type": "Одежда", "size": "S", "difficulty": 2},
        {"name": "Шторы", "type": "Декор", "size": "L", "difficulty": 1},
        {"name": "Куртка", "type": "Одежда", "size": "M", "difficulty": 4},
    ]

    updater = PatternUpdate(data)

    condition = lambda p: p["type"] == "Одежда" and p["difficulty"] < 3
    modification = lambda p: {"difficulty": 5, "size": "M"}

    print("Превью изменений:")
    for original, modified in updater.preview(condition, modification):
        print(f"  {original['name']}: {original} -> {modified}")

    updated = updater.apply(condition, modification)
    print(f"\nОбновлено выкроек: {updated}")
    for p in data:
        print(f"  {p['name']}: {p}")

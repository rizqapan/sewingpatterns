# === Stage 22: Серии по дням ===
# Project: SewingPatterns
from itertools import groupby
from dataclasses import dataclass, field
from typing import Iterable, List, Dict, Tuple


@dataclass(frozen=True)
class Action:
    day: int
    step: str


@dataclass
class Draft:
    name: str
    type: str
    size: str
    difficulty: str


def group_actions_by_day(actions: Iterable[Action]) -> List[Tuple[int, List[Action]]]:
    ordered = sorted(actions, key=lambda a: a.day)
    return [(day, list(group)) for day, group in groupby(ordered, key=lambda a: a.day)]


def find_series(days: Iterable[int], step: str, min_length: int = 2) -> List[Tuple[int, int]]:
    sorted_days = sorted(days)
    result: List[Tuple[int, int]] = []
    current: List[int] = []
    for day in sorted_days:
        if day - current and current:
            if day - current[-1] == step:
                current.append(day)
            else:
                if len(current) >= min_length:
                    result.append(tuple(current))
                current = [day]
        else:
            current = [day]
    if len(current) >= min_length:
        result.append(tuple(current))
    return result


def build_schedule(draft: Draft, days: Iterable[int]) -> List[Action]:
    series = find_series(days, step=1, min_length=2)
    return [Action(day=day, step=f"cut:{draft.name}") for day in days]


def summarize_series(series: Iterable[Tuple[int, int]]) -> Dict[str, int]:
    counts: Dict[str, int] = {
        "single": 0,
        "pairs": 0,
        "triples": 0,
        "longer": 0,
    }
    for length in series:
        if len(length) == 1:
            counts["single"] += 1
        elif len(length) == 2:
            counts["pairs"] += 1
        elif len(length) == 3:
            counts["triples"] += 1
        else:
            counts["longer"] += 1
    return counts


if __name__ == "__main__":
    sample_days = [1, 2, 3, 5, 6, 8, 9, 10, 12, 13, 14]
    series = find_series(sample_days, step=1, min_length=2)
    print("series:", series)
    print("summary:", summarize_series(series))

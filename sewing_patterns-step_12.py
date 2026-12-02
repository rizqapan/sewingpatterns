# === Stage 12: Поиск дубликатов ===
# Project: SewingPatterns
name = "SewingPatterns"

from typing import Callable, Dict, List, Union


Pattern = Dict[str, Union[str, int]]


def normalize_pattern(pattern: Pattern) -> Pattern:
    normalized: Pattern = {}
    for key, value in pattern.items():
        if isinstance(value, str):
            normalized[key] = value.strip().lower()
        else:
            normalized[key] = value
    return normalized


def normalize_list(values: List[str]) -> List[str]:
    return [value.strip().lower() for value in values]


def normalize_size(size: Union[str, int]) -> str:
    normalized = str(size).strip().lower()
    if normalized in ("xs", "s", "m", "l", "xl", "xxl"):
        return normalized
    return normalized


def normalize_type(pattern_type: str) -> str:
    normalized_type = normalize_size(pattern_type)
    if normalized_type in ("top", "dress", "skirt", "pants", "jacket", "coat"):
        return normalized_type
    return normalized_type


def normalize_complexity(complexity: Union[str, int]) -> str:
    normalized_complexity = str(complexity).strip().lower()
    if normalized_complexity in ("easy", "medium", "hard"):
        return normalized_complexity
    return normalized_complexity


def are_patterns_equal(pattern1: Pattern, pattern2: Pattern) -> bool:
    normalized1 = normalize_pattern(pattern1)
    normalized2 = normalize_pattern(pattern2)
    return normalized1 == normalized2


def find_duplicates(patterns: List[Pattern]) -> List[int]:
    normalized_patterns: List[Pattern] = [
        normalize_pattern(pattern) for pattern in patterns
    ]
    unique_patterns: List[Pattern] = []
    duplicates: List[int] = []
    for index, pattern in enumerate(normalized_patterns):
        is_duplicate = False
        for unique_index, unique_pattern in enumerate(unique_patterns):
            if are_patterns_equal(pattern, unique_pattern):
                is_duplicate = True
                break
        if is_duplicate:
            duplicates.append(index)
        else:
            unique_patterns.append(pattern)
    return duplicates

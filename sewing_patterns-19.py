# === Stage 19: Месячный отчёт ===
# Project: SewingPatterns
from collections import defaultdict
from datetime import datetime


def _parse_month(value):
    parts = value.split("-")
    if len(parts) == 3:
        return int(parts[0]), int(parts[1])
    for layout in ("%Y-%m", "%Y%m", "%m/%Y", "%d.%m.%Y"):
        try:
            return datetime.strptime(value, layout).month, datetime.strptime(value, layout).year
        except ValueError:
            continue
    return None, None


def build_monthly_report(patterns, current_month):
    current_month = tuple(_parse_month(current_month))
    if current_month is None:
        raise ValueError("Неверный формат месяца")

    patterns = list(patterns)
    grouped = defaultdict(list)
    for pattern in patterns:
        month = _parse_month(pattern.get("month", "0"))
        grouped[(month[0], month[1])].append(pattern)

    current = grouped.get(current_month, [])
    previous = grouped.get((current_month[0] - 1, current_month[1]), [])

    total_patterns = len(current)
    total_parts = sum(len(p.get("parts", [])) for p in current)
    total_complexity = sum(p.get("complexity", 0) for p in current)
    average_parts = total_parts / total_patterns if total_patterns else 0.0

    prev_total_patterns = len(previous)
    prev_total_parts = sum(len(p.get("parts", [])) for p in previous)
    prev_total_complexity = sum(p.get("complexity", 0) for p in previous)
    prev_average_parts = prev_total_parts / prev_total_patterns if prev_total_patterns else 0.0

    complexity_change = (total_complexity - prev_total_complexity) / prev_total_complexity \
        if prev_total_complexity else 0.0
    parts_change = (total_parts - prev_total_parts) / prev_total_parts if prev_total_parts else 0.0
    patterns_change = (total_patterns - prev_total_patterns) / prev_total_patterns \
        if prev_total_patterns else 0.0

    return {
        "month": current_month,
        "total_patterns": total_patterns,
        "total_parts": total_parts,
        "total_complexity": total_complexity,
        "average_parts": round(average_parts, 2),
        "previous_month": (current_month[0] - 1, current_month[1]),
        "previous_total_patterns": prev_total_patterns,
        "previous_total_parts": prev_total_parts,
        "previous_total_complexity": prev_total_complexity,
        "previous_average_parts": round(prev_average_parts, 2),
        "patterns_change": round(patterns_change * 100, 2),
        "parts_change": round(parts_change * 100, 2),
        "complexity_change": round(complexity_change * 100, 2),
    }

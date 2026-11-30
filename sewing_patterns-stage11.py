# === Stage 11: Быстрые фильтры ===
# Project: SewingPatterns
from datetime import date, timedelta


def _parse(patterns):
    result = []
    for pattern in patterns:
        if not isinstance(pattern, dict):
            continue
        created = pattern.get("created")
        if isinstance(created, str):
            try:
                created = date.fromisoformat(created)
            except ValueError:
                continue
        result.append((pattern, created))
    return result


def filter_today(patterns):
    today = date.today()
    found = []
    for pattern, created in _parse(patterns):
        if isinstance(created, date):
            if created == today:
                found.append(pattern)
    return found


def filter_this_week(patterns):
    today = date.today()
    start_of_week = today - timedelta(days=today.weekday())
    end_of_week = start_of_week + timedelta(days=6)
    found = []
    for pattern, created in _parse(patterns):
        if isinstance(created, date):
            if start_of_week <= created <= end_of_week:
                found.append(pattern)
    return found


def filter_overdue(patterns):
    today = date.today()
    found = []
    for pattern, created in _parse(patterns):
        if isinstance(created, date):
            if created < today:
                found.append(pattern)
    return found

# === Stage 18: Недельный отчёт ===
# Project: SewingPatterns
def build_weekly_report(patterns, details, week_start):
    """Формирует недельный отчёт по выкройкам и деталям в виде таблицы."""
    headers = [
        "Выкройка", "Тип", "Размер", "Сложность",
        "Деталей", "Итог деталей",
    ]
    lines = ["+" + "-+-".join(["-" * len(h) for h in headers]) + "+",
             "|" + "|".join(headers) + "|"]
    for pattern in patterns:
        name = pattern.get("название", "")
        pattern_type = pattern.get("тип", "")
        size = pattern.get("размер", "")
        difficulty = pattern.get("сложность", "")
        pattern_id = name
        count = sum(1 for d in details if d.get("выкройка") == pattern_id)
        row = [name, pattern_type, size, difficulty, str(count), str(count)]
        lines.append("|" + "|".join(row) + "|")
    lines.append("+" + "-+-".join(["-" * len(h) for h in headers]) + "+")
    return "\n".join(lines)


def format_header():
    headers = ["Недельный отчёт", "СewingPatterns", "Библиотека выкроек"]
    width = max(len(h) for h in headers) + 2
    return "═" * width + "\n" + "║ " + " ".join(headers.ljust(width - 2) for headers in ["Недельный отчёт", "СewingPatterns", "Библиотека выкроек"]) + " ║\n" + "═" * width


def render_weekly_table(patterns, details, week_start):
    headers = ["№", "Выкройка", "Тип", "Размер", "Сложность", "Деталей"]
    total_details = 0
    table = [
        "+" + "-+-".join(["-" * len(h) for h in headers]) + "+",
        "|" + "|".join(headers) + "|",
    ]
    for i, pattern in enumerate(patterns, start=1):
        name = pattern.get("название", "")
        pattern_type = pattern.get("тип", "")
        size = pattern.get("размер", "")
        difficulty = pattern.get("сложность", "")
        count = sum(1 for d in details if d.get("выкройка") == name)
        total_details += count
        row = [str(i), name, pattern_type, size, difficulty, str(count)]
        table.append("|" + "|".join(row) + "|")
    table.append("+" + "-+-".join(["-" * len(h) for h in headers]) + "+")
    table.append("|" + "|".join(["ИТОГО", "", "", "", "", str(total_details)]) + "|")
    table.append("+" + "-+-".join(["-" * len(h) for h in headers]) + "+")
    return "\n".join(table)

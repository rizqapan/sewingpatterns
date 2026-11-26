# === Stage 9: Группировка ===
# Project: SewingPatterns
def group_by_type(patterns):
    grouped = {}
    for pattern in patterns:
        pattern_type = pattern["type"]
        grouped.setdefault(pattern_type, []).append(pattern)
    return grouped


def count_by_type(patterns):
    return {pattern_type: len(items) for pattern_type, items in group_by_type(patterns).items()}


def summarize_patterns(patterns):
    grouped = group_by_type(patterns)
    summary = {}
    for pattern_type, items in grouped.items():
        summary[pattern_type] = {
            "count": len(items),
            "names": [item["name"] for item in items],
            "sizes": [item["size"] for item in items],
            "difficulties": [item["difficulty"] for item in items],
        }
    return summary


if __name__ == "__main__":
    sample = [
        {"name": "Классическое платье", "type": "платье", "size": "M", "difficulty": "средняя"},
        {"name": "Сарафан", "type": "платье", "size": "S", "difficulty": "легкая"},
        {"name": "Брюки", "type": "нижнее бельё", "size": "L", "difficulty": "средняя"},
        {"name": "Футболка", "type": "верх", "size": "M", "difficulty": "легкая"},
        {"name": "Юбка", "type": "нижнее бельё", "size": "M", "difficulty": "средняя"},
    ]

    print("Группировка по типу выкройки:")
    for pattern_type, items in summarize_patterns(sample).items():
        print(f"  {pattern_type}: {items['count']} шт.")
        for name in items["names"]:
            print(f"    - {name} ({items['sizes']}, {items['difficulties']})")

    print("\nКоличество выкроек по типам:")
    for pattern_type, count in count_by_type(sample).items():
        print(f"  {pattern_type}: {count}")

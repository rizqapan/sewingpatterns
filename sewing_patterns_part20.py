# === Stage 20: Скользящее среднее ===
# Project: SewingPatterns
import statistics

class SewingPattern:
    def __init__(self, name, pattern_type, size, difficulty, numeric_indicator):
        self.name = name
        self.pattern_type = pattern_type
        self.size = size
        self.difficulty = difficulty
        self.numeric_indicator = numeric_indicator

    @property
    def moving_average(self, window=3):
        if len(self.numeric_indicator) < window:
            return None
        return statistics.mean(self.numeric_indicator[-window:])

def calculate_moving_average(patterns, numeric_field, window=3):
    averages = []
    for pattern in patterns:
        values = getattr(pattern, numeric_field)
        if len(values) < window:
            averages.append(None)
        else:
            averages.append(statistics.mean(values[-window:]))
    return averages

if __name__ == "__main__":
    pattern1 = SewingPattern("Dress", "garment", "M", "medium", [10, 12, 11, 13])
    pattern2 = SewingPattern("Skirt", "garment", "S", "easy", [5, 7, 6])
    pattern3 = SewingPattern("Blouse", "garment", "L", "hard", [8, 9, 10, 11, 12])

    patterns = [pattern1, pattern2, pattern3]
    results = calculate_moving_average(patterns, "numeric_indicator", window=3)
    for pattern, average in zip(patterns, results):
        print(f"{pattern.name}: скользящее среднее = {average}")

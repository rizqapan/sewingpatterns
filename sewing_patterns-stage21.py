# === Stage 21: Аномальные значения ===
# Project: SewingPatterns
from statistics import mean, stdev


def detect_anomalies(values, threshold=2.0):
    if len(values) < 2:
        return []
    avg = mean(values)
    sd = stdev(values)
    if sd == 0:
        return []
    return [v for v in values if abs(v - avg) > threshold * sd]

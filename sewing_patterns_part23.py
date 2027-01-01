# === Stage 23: Подбор размера ===
# Project: SewingPatterns
import bisect


_SIZE_ORDER = ["XS", "S", "M", "L", "XL", "XXL"]


class SizeChart:
    def __init__(self, name, chest_cm):
        self.name = name
        self.chest_cm = chest_cm


class Pattern:
    def __init__(self, name, size=None):
        self.name = name
        self.size = size


class SizeSelector:
    """Подбирает размер выкройки по меркам пользователя."""

    def __init__(self, patterns, size_charts):
        self.patterns = patterns
        self.size_charts = {c.name: c for c in size_charts}

    def _find_size_index(self, measurement):
        return bisect.bisect_left(_SIZE_ORDER, measurement)

    def select(self, chest_cm, pattern):
        chart = self.size_charts.get(pattern.name)
        if chart is None:
            return None
        idx = self._find_size_index(chest_cm)
        if idx >= len(_SIZE_ORDER):
            idx = len(_SIZE_ORDER) - 1
        size = _SIZE_ORDER[idx]
        return Pattern(pattern.name, size)


if __name__ == "__main__":
    charts = [
        SizeChart("Top", 80),
        SizeChart("Top", 90),
        SizeChart("Top", 100),
        SizeChart("Top", 110),
        SizeChart("Top", 120),
        SizeChart("Top", 130),
    ]
    selector = SizeSelector([charts[0]], charts)
    chosen = selector.select(115, charts[0])
    print(chosen.name, chosen.size)

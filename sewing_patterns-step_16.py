# === Stage 16: История изменений ===
# Project: SewingPatterns
from datetime import datetime


class Change:
    def __init__(self, field, value, reason):
        self.field = field
        self.value = value
        self.reason = reason
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "field": self.field,
            "value": self.value,
            "reason": self.reason,
            "timestamp": self.timestamp,
        }

    def __repr__(self):
        return (
            f"Change(field={self.field!r}, value={self.value!r}, "
            f"reason={self.reason!r}, timestamp={self.timestamp!r})"
        )


class ChangeLog:
    def __init__(self):
        self.changes = []

    def add(self, field, value, reason):
        change = Change(field, value, reason)
        self.changes.append(change)
        return change

    def get(self, field, value):
        return [c for c in self.changes if c.field == field and c.value == value]

    def get_field_history(self, field):
        return [c for c in self.changes if c.field == field]

    def get_recent(self, limit):
        return self.changes[-limit:]

    def clear(self):
        self.changes = []

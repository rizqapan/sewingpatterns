# === Stage 10: Постраничный вывод ===
# Project: SewingPatterns
from dataclasses import dataclass, field
from typing import Iterator, List, Tuple


@dataclass
class Page:
    page: int
    size: int


@dataclass
class PaginatedList:
    items: List[object]
    page: int = 1
    size: int = 10

    def __post_init__(self) -> None:
        if self.size <= 0:
            raise ValueError("size должен быть больше нуля")
        if self.page < 1:
            raise ValueError("page должен быть больше нуля")
        self.items = list(self.items)

    @property
    def total_pages(self) -> int:
        return max(1, (len(self.items) + self.size - 1) // self.size)

    def __len__(self) -> int:
        return self.total_pages

    def __iter__(self) -> Iterator[List[object]]:
        return iter(self.pages)

    def pages(self) -> Iterator[List[object]]:
        for start in range(0, len(self.items), self.size):
            yield self.items[start:start + self.size]

    def item_count(self) -> int:
        return len(self.items)

    def has_next(self) -> bool:
        return self.page < self.total_pages

    def has_prev(self) -> bool:
        return self.page > 1

    def next_page(self) -> "PaginatedList":
        if not self.has_next():
            raise IndexError("последняя страница")
        return PaginatedList(self.items, self.page + 1, self.size)

    def prev_page(self) -> "PaginatedList":
        if not self.has_prev():
            raise IndexError("первая страница")
        return PaginatedList(self.items, self.page - 1, self.size)

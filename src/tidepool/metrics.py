"""Lightweight counter registry with an optional Prometheus bridge."""
from __future__ import annotations

from collections import defaultdict


class Metrics:
    def __init__(self):
        self._counters: dict[str, int] = defaultdict(int)

    def incr(self, name: str, by: int = 1) -> None:
        self._counters[name] += by

    def snapshot(self) -> dict[str, int]:
        return dict(self._counters)

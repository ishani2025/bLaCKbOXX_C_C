"""Background health checks for idle connections."""
from __future__ import annotations

import asyncio


class HealthCheck:
    def __init__(self, pool, interval: float = 15.0):
        self._pool = pool
        self._interval = interval
        self._task: asyncio.Task | None = None

    def start(self) -> None:
        if self._task is None:
            self._task = asyncio.create_task(self._run())

    def stop(self) -> None:
        if self._task:
            self._task.cancel()
            self._task = None

    async def _run(self) -> None:
        try:
            while True:
                await asyncio.sleep(self._interval)
                await self._probe()
        except asyncio.CancelledError:
            pass

    async def _probe(self) -> None:
        # Probe a bounded number of idle connections per cycle.
        pass

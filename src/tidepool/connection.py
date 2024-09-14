"""Connection wrapper tracking liveness."""
from __future__ import annotations


class Connection:
    def __init__(self, raw, pool):
        self._raw = raw
        self._pool = pool
        self.broken = False

    async def fetch(self, query: str, *args):
        try:
            return await self._raw.fetch(query, *args)
        except Exception:
            self.broken = True
            raise

    async def execute(self, query: str, *args):
        try:
            return await self._raw.execute(query, *args)
        except Exception:
            self.broken = True
            raise

    async def ping(self) -> bool:
        try:
            await self._raw.fetch("select 1")
            return True
        except Exception:
            self.broken = True
            return False

    async def close(self) -> None:
        with_close = getattr(self._raw, "close", None)
        if with_close:
            await with_close()

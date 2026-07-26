"""PostgreSQL backend using asyncpg."""
from __future__ import annotations


class PostgresBackend:
    def __init__(self, dsn: str, **options):
        self._dsn = dsn  # redacted in repr
        self._options = options

    async def connect(self):
        import asyncpg  # imported lazily so the dep stays optional
        return await asyncpg.connect(self._dsn, **self._options)

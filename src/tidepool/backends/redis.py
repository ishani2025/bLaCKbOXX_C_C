"""Redis backend adapter."""
from __future__ import annotations


class RedisBackend:
    def __init__(self, url: str, **options):
        self._url = url
        self._options = options

    async def connect(self):
        import redis.asyncio as redis
        return redis.from_url(self._url, **self._options)

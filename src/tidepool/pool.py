"""Bounded async connection pool."""
from __future__ import annotations

import asyncio
import contextlib
from typing import AsyncIterator

from .connection import Connection
from .health import HealthCheck
from .metrics import Metrics


class PoolClosed(RuntimeError):
    pass


class Pool:
    def __init__(self, backend, *, min_size: int = 1, max_size: int = 10,
                 acquire_timeout: float = 30.0):
        if min_size > max_size:
            raise ValueError("min_size cannot exceed max_size")
        self._backend = backend
        self._min = min_size
        self._max = max_size
        self._acquire_timeout = acquire_timeout
        self._idle: asyncio.LifoQueue[Connection] = asyncio.LifoQueue()
        self._size = 0
        self._closed = False
        self._health = HealthCheck(self)
        self._metrics = Metrics()

    async def start(self) -> None:
        for _ in range(self._min):
            await self._grow()
        self._health.start()

    async def _grow(self) -> Connection:
        raw = await self._backend.connect()
        conn = Connection(raw, self)
        self._size += 1
        await self._idle.put(conn)
        self._metrics.incr("connections_opened")
        return conn

    @contextlib.asynccontextmanager
    async def acquire(self) -> AsyncIterator[Connection]:
        if self._closed:
            raise PoolClosed("pool is draining")
        conn = await self._checkout()
        try:
            yield conn
        finally:
            await self._checkin(conn)

    async def _checkout(self) -> Connection:
        if self._idle.empty() and self._size < self._max:
            await self._grow()
        try:
            conn = await asyncio.wait_for(self._idle.get(), self._acquire_timeout)
        except asyncio.TimeoutError as exc:
            self._metrics.incr("acquire_timeouts")
            raise TimeoutError("timed out waiting for a connection") from exc
        self._metrics.incr("checkouts")
        return conn

    async def _checkin(self, conn: Connection) -> None:
        if conn.broken:
            await self._discard(conn)
            return
        await self._idle.put(conn)

    async def _discard(self, conn: Connection) -> None:
        self._size -= 1
        await conn.close()
        self._metrics.incr("connections_closed")

    async def drain(self, timeout: float = 10.0) -> None:
        self._closed = True
        self._health.stop()
        deadline = asyncio.get_event_loop().time() + timeout
        while self._size > 0 and asyncio.get_event_loop().time() < deadline:
            try:
                conn = self._idle.get_nowait()
            except asyncio.QueueEmpty:
                await asyncio.sleep(0.05)
                continue
            await self._discard(conn)

    @property
    def size(self) -> int:
        return self._size

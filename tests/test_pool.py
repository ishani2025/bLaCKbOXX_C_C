import asyncio
import pytest
from tidepool.pool import Pool


class FakeRaw:
    async def fetch(self, q, *a):
        return [(1,)]
    async def close(self):
        return None


class FakeBackend:
    async def connect(self):
        return FakeRaw()


@pytest.mark.asyncio
async def test_acquire_and_release():
    pool = Pool(FakeBackend(), min_size=1, max_size=2)
    await pool.start()
    async with pool.acquire() as conn:
        rows = await conn.fetch("select 1")
        assert rows == [(1,)]
    await pool.drain()
    assert pool.size == 0


@pytest.mark.asyncio
async def test_max_size_respected():
    pool = Pool(FakeBackend(), min_size=1, max_size=2)
    await pool.start()
    async with pool.acquire():
        async with pool.acquire():
            assert pool.size <= 2
    await pool.drain()

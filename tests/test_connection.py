import pytest
from tidepool.connection import Connection


class FlakyRaw:
    def __init__(self, fail=False):
        self.fail = fail
    async def fetch(self, q, *a):
        if self.fail:
            raise RuntimeError("boom")
        return [(1,)]


@pytest.mark.asyncio
async def test_ping_marks_broken_on_failure():
    conn = Connection(FlakyRaw(fail=True), pool=None)
    ok = await conn.ping()
    assert ok is False
    assert conn.broken is True

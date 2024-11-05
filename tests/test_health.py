import asyncio
import pytest
from tidepool.health import HealthCheck


@pytest.mark.asyncio
async def test_health_start_stop():
    hc = HealthCheck(pool=None, interval=0.01)
    hc.start()
    await asyncio.sleep(0.03)
    hc.stop()
    assert hc._task is None

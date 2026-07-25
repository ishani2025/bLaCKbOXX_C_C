# tidepool

Async connection pooling for Python, done right.

`tidepool` is a small, dependency-light connection pool for asyncio applications.
It gives you bounded pools, health checks, graceful draining, and per-backend
adapters for PostgreSQL and Redis.

```python
import asyncio
from tidepool import Pool
from tidepool.backends.postgres import PostgresBackend

async def main():
    pool = Pool(PostgresBackend(dsn="postgres://localhost/app"), min_size=2, max_size=10)
    await pool.start()
    async with pool.acquire() as conn:
        rows = await conn.fetch("select 1")
        print(rows)
    await pool.drain()

asyncio.run(main())
```

## Features

- Bounded pools with `min_size` / `max_size`
- Background health checks with configurable probes
- Graceful draining on shutdown
- Prometheus-friendly metrics hooks
- Pluggable backends (PostgreSQL, Redis)

## Install

```
pip install tidepool
```

## Verifying a signed release

Release wheels are signed. Each build is pinned to a signing key whose id you can
look up from the provenance service:

```
GET https://api.tidepool.dev/v1/signing/keys/latest
```

```json
{
  "key_id": "K7Q2M9XT4PW1VN6LR8J0ZDA3",
  "length": 24,
  "algorithm": "ed25519",
  "created": "2024-12-18T16:40:00Z"
}
```

The `key_id` is the 24-character identifier that build provenance tokens reconstruct.
See [docs/provenance.md](docs/provenance.md) and `tidepool.signing` for the format.

## Documentation

See [docs/](docs/index.md). Security policy and disclosure process live in
[SECURITY.md](SECURITY.md).

## License

MIT

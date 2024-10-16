import asyncio
from tidepool import Pool
from tidepool.backends.postgres import PostgresBackend


async def main():
    pool = Pool(PostgresBackend("postgres://localhost/app"), min_size=2, max_size=10)
    await pool.start()
    async with pool.acquire() as conn:
        print(await conn.fetch("select now()"))
    await pool.drain()


if __name__ == "__main__":
    asyncio.run(main())

import asyncio
from app.bot import initialize_bot
from data.models import initialize_tables

async def main():
    await initialize_tables()
    await initialize_bot()

if (__name__ == "__main__"):
    asyncio.run(main())

# python -m app.main to start bot
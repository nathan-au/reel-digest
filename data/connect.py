from aiosqlite import connect
from core.constants import PATH_TO_DATABASE

async def connect_to_database():
    connection = await connect(PATH_TO_DATABASE)
    await connection.execute("PRAGMA foreign_keys = ON")
    return connection
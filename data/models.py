from data.connect import connect_to_database

async def create_users_table():
    connection = await connect_to_database()
    await connection.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, first_name TEXT)")
    await connection.commit()
    await connection.close()

async def create_reels_table():
    connection = await connect_to_database()
    await connection.execute("CREATE TABLE IF NOT EXISTS reels (id TEXT PRIMARY KEY, url TEXT, summary TEXT, duration REAL)")   
    await connection.commit()
    await connection.close()

async def create_user_reels_table():
    connection = await connect_to_database()
    await connection.execute("CREATE TABLE IF NOT EXISTS user_reels (user_id INTEGER, reel_id TEXT, created_at  DATETIME DEFAULT CURRENT_TIMESTAMP, PRIMARY KEY (user_id, reel_id), FOREIGN KEY (user_id) REFERENCES users(id), FOREIGN KEY (reel_id) REFERENCES reels(id))")
    await connection.commit()
    await connection.close()

async def initialize_tables():
    await create_users_table()
    await create_reels_table()
    await create_user_reels_table()
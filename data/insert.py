from data.connect import connect_to_database

async def insert_user(id, first_name):
    connection = await connect_to_database()
    await connection.execute("INSERT OR IGNORE INTO users (id, first_name) VALUES (?, ?)", (id, first_name))
    await connection.commit()
    await connection.close()

async def insert_reel(id, url, summary, duration):
    connection = await connect_to_database()
    await connection.execute("INSERT OR IGNORE INTO reels (id, url, summary, duration) VALUES (?, ?, ?, ?)", (id, url, summary, duration))
    await connection.commit()
    await connection.close()

async def insert_user_reel(user_id, reel_id):
    connection = await connect_to_database()
    await connection.execute("INSERT OR IGNORE INTO user_reels (user_id, reel_id) VALUES (?, ?)", (user_id, reel_id))
    await connection.commit()
    await connection.close()
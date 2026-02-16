import asyncio
from data.connect import connect_to_database

async def print_table(table):
    connection = await connect_to_database()
    cursor = await connection.execute("SELECT * FROM " + table)
    rows = await cursor.fetchall()

    print(table + " (" + str(len(rows)) + "):")
    if (rows):
        for row in rows:
            print(row)
    else:
        print(table + " is empty.")

    await cursor.close()
    await connection.close()

async def print_total_duration():
    connection = await connect_to_database()
    cursor = await connection.execute("SELECT SUM(duration) FROM reels")
    row = await cursor.fetchone()
    total_duration = row[0]
    await cursor.close()
    await connection.close()

    if (total_duration == None):
        total_duration = 0

    duration_minutes = int(total_duration // 60)
    duration_seconds = int(total_duration % 60)

    print("Total Duration: " + str(duration_minutes) + " minutes and " + str(duration_seconds) + " seconds.")

if (__name__ == "__main__"):
    asyncio.run(print_table("users"))
    # asyncio.run(print_table("reels"))
    asyncio.run(print_table("user_reels"))
    asyncio.run(print_total_duration())

# python -m data.utils to run utils
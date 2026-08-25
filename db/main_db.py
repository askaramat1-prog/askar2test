import aiosqlite

from db import queries


DATABASE = "db/books.db"

async def init_db():
    async with aiosqlite.connect(DATABASE) as db:
        await db.execute(queries.create_books_table)
        await db.execute(queries.create_books_detail_table)
        await db.commit()

async def add_book(book_id, name, author, genre):
    async with aiosqlite.connect(DATABASE) as db:
        await db.execute(
            queries.insert_book,
            (book_id, name, author)
        )

        await db.execute(
            queries.insert_book_detail,
            (book_id, genre)
        )

        await db.commit()
        
async def get_books_from_db():
    async with aiosqlite.connect(DATABASE) as db:
        cursor = await db.execute(queries.select_books)
        books = await cursor.fetchall()
        await cursor.close()
    return books
from typing import List, Dict
from uuid import UUID

books: List[Dict] = []


async def get_all():
    return books


async def get_by_id(book_id: UUID):
    for book in books:
        if book["id"] == book_id:
            return book
    return None


async def add(book: Dict):
    books.append(book)
    return book


async def delete(book_id: UUID):
    global books
    books = [b for b in books if b["id"] != book_id]
    
from repository import book_repository
from uuid import uuid4, UUID


async def get_books(status=None, author=None, sort_by=None):

    books = await book_repository.get_all()

    if status:
        books = [b for b in books if b["status"] == status]

    if author:
        books = [b for b in books if b["author"] == author]

    if sort_by == "title":
        books = sorted(books, key=lambda x: x["title"])

    if sort_by == "year":
        books = sorted(books, key=lambda x: x["year"])

    return books


async def get_book(book_id: UUID):
    return await book_repository.get_by_id(book_id)


async def create_book(book_data):

    book = book_data.dict()
    book["id"] = uuid4()

    return await book_repository.add(book)


async def delete_book(book_id: UUID):

    book = await book_repository.get_by_id(book_id)

    if book:
        await book_repository.delete(book_id)

    return
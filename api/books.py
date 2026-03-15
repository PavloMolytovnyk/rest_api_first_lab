from fastapi import APIRouter, HTTPException
from typing import List, Optional
from uuid import UUID

from schemas.book import BookCreate, BookResponse
from services import book_service

router = APIRouter(prefix="/books", tags=["books"])


@router.get("/", response_model=List[BookResponse])
async def get_books(
        status: Optional[str] = None,
        author: Optional[str] = None,
        sort_by: Optional[str] = None
):
    return await book_service.get_books(status, author, sort_by)


@router.get("/{book_id}", response_model=BookResponse)
async def get_book(book_id: UUID):

    book = await book_service.get_book(book_id)

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    return book


@router.post("/", response_model=BookResponse, status_code=201)
async def create_book(book: BookCreate):

    return await book_service.create_book(book)


@router.delete("/{book_id}", status_code=204)
async def delete_book(book_id: UUID):

    await book_service.delete_book(book_id)

    return
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

class Book(BaseModel):
    id: int
    title: str
    author: str
    price: float
    in_stock: bool = True

books_db: dict[int, Book] = {}
app = FastAPI()

@app.post("/books", status_code=201)
async def publish_book(book: Book) -> Book:
    if book.id in books_db:
        raise HTTPException(status_code=409, detail=f"Book with id {book.id} already exists")
    books_db[book.id] = book
    return book

@app.get("/books")
async def get_books(in_stock_only: bool = False) -> list[Book]:
    books = books_db.values()
    if in_stock_only:
        return [book for book in books if book.in_stock]
    return list(books)

@app.get("/books/{book_id}")
async def get_book(book_id: int) -> Book:
    book = books_db.get(book_id)

    if book is None:
        raise HTTPException(status_code=404, detail=f"Book with id {book_id} was not found")
    return book

@app.delete("/books/{book_id}", status_code=204)
async def delete(book_id: int):
    book = books_db.get(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail=f"Book with id {book_id} was not found")
    del books_db[book_id]
# Problem: Build a Bookstore API with FastAPI

## Setup

1. Install dependencies: `pip install fastapi uvicorn`
2. Create a file `main.py`

## Requirements

Build a FastAPI server that manages a simple in-memory bookstore. Implement the following:

### 1. Pydantic model `Book` with fields:

- `id: int`
- `title: str`
- `author: str`
- `price: float`
- `in_stock: bool = True`

### 2. Endpoints

- `POST /books` — Accepts a `Book` object in the request body, stores it in an in-memory list/dict, and returns the created book.
- `GET /books` — Returns the list of all books. Should support an optional query parameter `in_stock_only: bool = False` that filters results.
- `GET /books/{book_id}` — Returns a single book by ID, or a 404 error (using `HTTPException`) if not found.

### 3. Run the server

```kotlin
uvicorn main:app --reload
```

### 4. Test with Postman

- Send a `POST` request to `http://127.0.0.1:8000/books` with a JSON body matching the `Book` model.
- Send a `GET` request to `/books` and confirm the book appears.
- Send a `GET` request to `/books/999` (nonexistent ID) and confirm you get a 404.

**Stretch goal:** Add a `DELETE /books/{book_id}` endpoint.

---

**Example request body for POST /books:**

```json
{
  "id": 1,
  "title": "Dune",
  "author": "Frank Herbert",
  "price": 15.99,
  "in_stock": true
}
```

**Expected GET /books/1 response:**

```json
{
  "id": 1,
  "title": "Dune",
  "author": "Frank Herbert",
  "price": 15.99,
  "in_stock": true
}
```
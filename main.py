from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

class Book:
    books = {}
    current_id = 1

    def __init__(self, title, genre, author):
        self.id = Book.current_id
        self.title = title
        self.genre = genre
        self.author = author
        Book.current_id += 1

    def create(self):
        Book.books[self.id] = self

    @staticmethod
    def get(book_id: int):
        return Book.books.get(book_id)

    def update(self):
        Book.books[self.id] = self

    @staticmethod
    def delete(book_id: int):
        if book_id in Book.books:
            del Book.books[book_id]


class BookAPI(BaseModel):
    title: str
    genre: str
    author: str


app = FastAPI()

@app.get("/hello")
async def index():
    return {"message": "Hello World"}

@app.get("/book/{book_id}")
async def get_book(book_id: int):
    book = Book.get(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return {
        "id": book.id,
        "title": book.title,
        "genre": book.genre,
        "author": book.author
    }

@app.post("/book/")
async def create_book(new_book: BookAPI):
    book = Book(new_book.title, new_book.genre, new_book.author)
    book.create()
    return {"message": "Book created", "id": book.id}

@app.put("/book/{book_id}")
async def update_book(book_id: int, book: BookAPI):
    found_book = Book.get(book_id)
    if not found_book:
        raise HTTPException(status_code=404, detail="Book not found")
    found_book.title = book.title
    found_book.genre = book.genre
    found_book.author = book.author
    found_book.update()
    return {"message": "Book updated"}

@app.delete("/book/{book_id}")
async def delete_book(book_id: int):
    book = Book.get(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    Book.delete(book_id)
    return {"message": "Book deleted"}

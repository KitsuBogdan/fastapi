from fastapi import FastAPI, HTTPException, Query
from typing import Annotated
from pydantic import BaseModel, Field

app = FastAPI()
library = {}

class Book(BaseModel):
    title: str = Field(..., title = "Назва книги", description = "Назва книги повинна бути вказана", min_length = 1)
    author: str = Field(..., title = "Автор", description = "Імʼя автора", min_length = 1, max_length = 50)
    pages: int = Field(..., title = "Кількість сторінок", description = "Кількість сторінок маж бути більше 10", gt = 10)


@app.post("/books/", response_model = Book)
async def create_book(book:Book):
    author = book.author
    if author not in library:
        library[author] = []
    library[author].append(book)
    return book

@app.get("/books/")
async def get_books(author: str = Query(..., title = "Автор", description = "Імʼя автора", min_length = 1, max_length = 50)):
    if author not in library:
        raise HTTPException(status_code = 404, detail = "Автор не знайдений")
    return library[author]

@app.put("/books/")
async def update_book(book:Book):
    author = book.author
    if author not in library:
         raise HTTPException(status_code = 404, detail = "Автор не знайдений")

    for b in library[author]:
        if b.title == book.title:
            b.pages = book.pages
            return {"message": "Книга оновлена"}
    raise HTTPException(status_code = 404, detail = "Книга не знайдена")


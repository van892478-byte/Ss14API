from fastapi import FastAPI, status, Depends, HTTPException
from sqlalchemy.orm import Session
from database import Base, engine, handle_connect_DB
from schemas import BookCreate, BookResponse
import models
import User_service

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def check_server():
    return {"message": "API quản lý thư viện sách đang chạy"}

@app.get("/books", response_model=list[BookResponse], status_code=status.HTTP_200_OK)
def get_books(db: Session = Depends(handle_connect_DB)):
    return User_service.get_all_books(db)

@app.get("/books/search", response_model=list[BookResponse], status_code=status.HTTP_200_OK)
def search_books(keyword: str, db: Session = Depends(handle_connect_DB)):
    return User_service.search_book_by_title(db, keyword)

@app.get("/books/sort", response_model=list[BookResponse], status_code=status.HTTP_200_OK)
def sort_books(order: str = "desc", db: Session = Depends(handle_connect_DB)):
    return User_service.sort_book_by_category(db, order)

@app.get("/books/{book_id}", response_model=BookResponse, status_code=status.HTTP_200_OK)
def get_book_detail(book_id: int, db: Session = Depends(handle_connect_DB)):
    book = User_service.get_book_by_id(db, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy sách")
    return book

@app.post("/books", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(new_book: BookCreate, db: Session = Depends(handle_connect_DB)):
    return User_service.create_book(db, new_book)

@app.put("/books/{book_id}", response_model=BookResponse, status_code=status.HTTP_200_OK)
def update_book(book_id: int, update_book: BookCreate, db: Session = Depends(handle_connect_DB)):
    book = User_service.update_book(db, book_id, update_book)
    if book is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy sách")
    return book

@app.delete("/books/{book_id}", status_code=status.HTTP_200_OK)
def delete_book(book_id: int, db: Session = Depends(handle_connect_DB)):
    book = User_service.delete_book(db, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy sách")
    return {"message": "Xóa sách thành công"}
from sqlalchemy.orm import Session
from models import Book
from schemas import BookCreate

def get_all_books(db: Session):
    return db.query(Book).all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

def create_book(db: Session, new_book: BookCreate):
    book = Book(title=new_book.title, author=new_book.author, category=new_book.category)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

def update_book(db: Session, book_id: int, update_book: BookCreate):
    book = db.query(Book).filter(Book.id == book_id).first()
    if book is None:
        return None
    book.title = update_book.title
    book.author = update_book.author
    book.category = update_book.category
    db.commit()
    db.refresh(book)
    return book

def delete_book(db: Session, book_id: int):
    book = db.query(Book).filter(Book.id == book_id).first()
    if book is None:
        return None
    db.delete(book)
    db.commit()
    return book

def search_book_by_title(db: Session, keyword: str):
    return db.query(Book).filter(Book.title.like(f"%{keyword}%")).all()

def sort_book_by_category(db: Session, order: str):
    if order == "asc":
        return db.query(Book).order_by(Book.category.asc()).all()
    return db.query(Book).order_by(Book.category.desc()).all()
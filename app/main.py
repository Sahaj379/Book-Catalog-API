from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app import models, schemas
from app.routes.books import router

from fastapi import HTTPException

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Book Catalog API Running"}


@app.post("/books", response_model=schemas.BookResponse)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):

    new_book = models.Book(
        title=book.title,
        author=book.author,
        genre=book.genre,
        publication_year=book.publication_year,
        availability=book.availability
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book


@app.get("/books", response_model=list[schemas.BookResponse])
def get_books(db: Session = Depends(get_db)):

    books = db.query(models.Book).all()

    return books

@app.get("/books/{book_id}", response_model=schemas.BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):

    book = db.query(models.Book).filter(
        models.Book.id == book_id
    ).first()

    return book


@app.put("/books/{book_id}", response_model=schemas.BookResponse)
def update_book(
    book_id: int,
    updated_book: schemas.BookCreate,
    db: Session = Depends(get_db)
):

    book = db.query(models.Book).filter(
        models.Book.id == book_id
    ).first()

    if not book:
        return {"message": "Book not found"}

    book.title = updated_book.title
    book.author = updated_book.author
    book.genre = updated_book.genre
    book.publication_year = updated_book.publication_year
    book.availability = updated_book.availability

    db.commit()
    db.refresh(book)

    return book

@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):

    book = db.query(models.Book).filter(
        models.Book.id == book_id
    ).first()

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    db.delete(book)
    db.commit()

    return {"message": "Book deleted successfully"}

@app.get("/books/search/")
def search_books(
    title: str = None,
    author: str = None,
    db: Session = Depends(get_db)
):

    query = db.query(models.Book)

    if title:
        query = query.filter(
            models.Book.title.ilike(f"%{title}%")
        )

    if author:
        query = query.filter(
            models.Book.author.ilike(f"%{author}%")
        )

    books = query.all()

    return books

@app.get("/books")
def get_books(
    page: int = 1,
    limit: int = 5,
    sort_by: str = None,
    db: Session = Depends(get_db)
):

    query = db.query(models.Book)

    if sort_by == "title":
        query = query.order_by(models.Book.title)

    elif sort_by == "publication_year":
        query = query.order_by(
            models.Book.publication_year
        )

    books = query.offset(
        (page - 1) * limit
    ).limit(limit).all()

    return books

@app.get("/books")
def get_books(
    available: bool = None,
    db: Session = Depends(get_db)
):

    query = db.query(models.Book)

    if available is not None:
        query = query.filter(
            models.Book.availability == available
        )

    return query.all()
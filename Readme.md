# Book Catalog API

A RESTful API built using FastAPI, MySQL, and SQLAlchemy for managing a library's book catalog.

## Features

* Create a new book
* Retrieve all books
* Retrieve a book by ID
* Update book details
* Delete books
* Search books by title
* Search books by author
* Pagination
* Sorting
* Availability filtering
* Timestamp tracking

## Technologies Used

* Python
* FastAPI
* MySQL
* SQLAlchemy
* Pydantic
* Uvicorn

## Installation

1. Clone the repository

2. Create a virtual environment

```bash
python -m venv venv
```

3. Activate the virtual environment

```bash
venv\Scripts\activate
```

4. Install dependencies

```bash
pip install -r requirements.txt
```

5. Run the application

```bash
uvicorn app.main:app --reload
```

## API Documentation

Open:

http://127.0.0.1:8000/docs

## Endpoints

* POST /books
* GET /books
* GET /books/{book_id}
* PUT /books/{book_id}
* DELETE /books/{book_id}
* GET /books/search

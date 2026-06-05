from pydantic import BaseModel, Field


class BookCreate(BaseModel):
    title: str
    author: str
    genre: str
    publication_year: int
    availability: bool


class BookResponse(BookCreate):
    id: int

    class Config:
        from_attributes = True
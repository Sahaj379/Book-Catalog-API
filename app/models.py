import datetime

from sqlalchemy import Column, DateTime, Integer, String, Boolean
from app.database import Base

#from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    author = Column(String(255), nullable=False)
    genre = Column(String(100), nullable=False)
    publication_year = Column(Integer, nullable=False)
    availability = Column(Boolean, default=True)
    
    created_at = Column(
    DateTime,
    default=datetime.utcnow
    )

    updated_at = Column(
    DateTime,
    default=datetime.utcnow,
    onupdate=datetime.utcnow
    )
from typing import Optional

from pydantic import BaseModel


class GenreCreate(BaseModel):
    category: str
    description: str


class GenreResponse(GenreCreate):
    id: int

    class Config:
        from_attributes = True


class MovieCreate(BaseModel):
    title: str
    image: Optional[str] = None
    video: Optional[str] = None

    genre_id: int


class MovieResponse(MovieCreate):
    id: int

    class Config:
        from_attributes = True

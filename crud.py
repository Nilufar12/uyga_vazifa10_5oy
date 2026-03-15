from pathlib import Path
import shutil

from fastapi import HTTPException, UploadFile
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from schemas import *
from models import *
from database import *


async def create_genre(genre: GenreCreate, db: AsyncSession) -> Genre:
    db_genre = Genre(**genre.model_dump())
    db.add(db_genre)
    await db.commit()
    await db.refresh(db_genre)
    return db_genre


async def read_genres(db: AsyncSession) -> list[GenreResponse]:
    stmt = await db.execute(select(Genre))
    db_genres = stmt.scalars().all()
    return [GenreResponse.model_validate(db_genre) for db_genre in db_genres]


async def read_genre(genre_id: int, db: AsyncSession) -> GenreResponse:
    db_genre = await db.get(Genre, genre_id)
    if genre_id is None:
        raise HTTPException(status_code=404, detail="Genre Not Found")
    return GenreResponse.model_validate(db_genre)


async def update_genre(genre_id: int, genre: GenreResponse, db: AsyncSession) -> GenreResponse:
    db_genre = await db.get(Genre, genre_id)
    if genre_id is None:
        raise HTTPException(status_code=404, detail='Genre Not Found')

    for attr, value in genre.model_dump().items():
        setattr(db_genre, attr, value)

    return GenreResponse.model_validate(db_genre)


async def delete_genre(genre_id: int, db: AsyncSession) -> dict:
    db_genre = await db.get(Genre, genre_id)
    if genre_id is None:
        raise HTTPException(status_code=404, detail='Genre Not Found')

    await db.delete(db_genre)
    await db.commit()
    return {'message': 'Genre deleted Successful'}


#-----
async def create_movie(movie: MovieCreate, db: AsyncSession, image: UploadFile = None, video: UploadFile = None) -> MovieResponse:

    if image:
        image_extension = image.filename.lower().split('.')[-1]
        if image_extension not in ['jpg', 'png']:
            raise HTTPException(status_code=400, detail='Only "jpg" and "png" files are allowed')

    if video:
        video_extension = video.filename.lower().split('.'[-1])
        if video_extension not in ['mp4', 'avi']:
            raise HTTPException(status_code=400, detail='Only "mp4" and "avi" files are allowed')

    db_movie = Movie(**movie.model_dump())
    db.add(db_movie)
    await db.commit()
    await db.refresh(db_movie)

    if image:
        image_path = Path(MEDIA_DIR) / f'movie_{db_movie.id}_image.{image_extension}'
        with image_path.open("wb") as buffer:
            shutil.copyfileobj(image.file, buffer)
        db_movie.image = str(image_path)

    if video:
        video_path = Path(MEDIA_DIR) / f"movie_{db_movie.id}_video.{video_extension}"
        with video_path.open("wb") as buffer:
            shutil.copyfileobj(video.file, buffer)
        db_movie.video = str(video_path)
    await db.commit()
    await db.refresh(db_movie)

    return MovieResponse.model_validate(db_movie)


async def read_movies(db: AsyncSession) -> list[MovieResponse]:
    stmt = await db.execute(select(Movie))
    db_movies = stmt.scalars().all()
    return [MovieResponse.model_validate(db_movie) for db_movie in db_movies]


async def read_movie(movie_id: int, db: AsyncSession) -> MovieResponse:
    db_movie = await db.get(Movie, movie_id)
    if db_movie is None:
        raise HTTPException(status_code=404, detail='Movie Not Found')
    return MovieResponse.model_validate(db_movie)


async def update_movie(movie_id: int, movie: MovieCreate, db: AsyncSession):
    db_movie = await db.get(Movie, movie_id)
    if db_movie is None:
        raise HTTPException(status_code=404, detail='Movie Not Found')

    for attr, value in movie.model_dump().items():
        setattr(movie, attr, value)

    return MovieResponse.model_validate(db_movie)


async def delete_movie(movie_id: int, db: AsyncSession) -> dict:
    db_movie = await db.get(Movie, movie_id)
    if db_movie is None:
        raise HTTPException(status_code=404, detail='Movie Not Found')
    await db.delete(db_movie)
    await db.commit()
    return {'message': 'Movie Deleted Successful'}

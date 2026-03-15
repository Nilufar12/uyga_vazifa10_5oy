from fastapi import APIRouter, Depends, UploadFile, Form, Body
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from typing import List

from crud import *


router = APIRouter(tags=['Movie'], prefix='/movies')


@router.post('/', response_model=MovieResponse)
async def create_movie_endpoint(
        title: str = Form(...),
        genre_id: int = Form(...),
        db: AsyncSession = Depends(get_db),
        image: UploadFile = None,
        video: UploadFile = None
):
    news = MovieCreate(title=title, genre_id=genre_id)
    return await create_movie(news, db, image, video)


@router.get('/', response_model=List[MovieResponse])
async def read_movies_endpoint(db: AsyncSession = Depends(get_db)):
    return await read_movies(db)


@router.get('/{movie_id}', response_model=MovieResponse)
async def read_movie_endpoint(movie_id: int, db: AsyncSession = Depends(get_db)):
    return await read_movie(movie_id, db)


@router.post('/{movie_id}', response_model=MovieResponse)
async def update_movie_endpoint(movie_id: int, movie: MovieCreate, db: AsyncSession = Depends(get_db)):
    return await update_movie(movie_id, movie, db)


@router.delete('/{movie_id}', response_model=dict)
async def delete_movie_endpoint(movie_id: int, db: AsyncSession = Depends(get_db)):
    return await delete_movie(movie_id, db)
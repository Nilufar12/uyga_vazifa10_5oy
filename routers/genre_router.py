from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from typing import List

from schemas import *
from database import *
from crud import *


router = APIRouter(tags=['Genre'], prefix='/genres')


@router.post('/', response_model=GenreResponse)
async def create_genre_endpoint(genre: GenreCreate, db: AsyncSession = Depends(get_db)):
    return await create_genre(genre, db)


@router.get('/', response_model=List[GenreResponse])
async def read_genres_endpoint(db: AsyncSession = Depends(get_db)):
    return await read_genres(db)


@router.get('/genre_id', response_model=GenreResponse)
async def read_genre_endpoint(genre_id: int, db: AsyncSession = Depends(get_db)):
    return await read_genre(genre_id, db)


@router.put('/genre_id', response_model=GenreResponse)
async def update_genre_endpoint(genre_id: int, genre: GenreCreate, db: AsyncSession = Depends(get_db)):
    return await update_genre(genre_id, genre, db)


@router.delete('/genre_id', response_model=dict)
async def delete_genre_endpoint(genre_id: int, db: AsyncSession = Depends(get_db)):
    return await delete_genre(genre_id, db)
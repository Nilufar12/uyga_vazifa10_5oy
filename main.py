from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.staticfiles import StaticFiles
import uvicorn

from routers.genre_router import router as genre_router
from routers.movie_rourter import router as movie_router

from database import *


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(lifespan=lifespan)
app.mount(f'/{MEDIA_DIR}', StaticFiles(directory=MEDIA_DIR), name='media')


app.include_router(genre_router)
app.include_router(movie_router)


if __name__ == '__main__':
    uvicorn.run(app)

from fastapi import FastAPI
from contextlib import asynccontextmanager

from fastapi.middleware.cors import CORSMiddleware

from core.database import create_tables
from routes.categories import router as categories_router
from routes.posts import router as posts_router
from routes.comments import router as comments_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup (no Alembic)
    create_tables()
    yield


app = FastAPI(
    title="Bloged API",
    description="FastAPI backend for the Bloged blogging platform",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS – allow the Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(categories_router)
app.include_router(posts_router)
app.include_router(comments_router)


@app.get("/")
def health_check():
    return {"status": "ok", "message": "Bloged API is running"}

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session as DBSession

from core.database import get_db
from schemas.post import PostCreate, PostResponse, PostListResponse
from services.post_service import PostService

router = APIRouter(prefix="/api/posts", tags=["posts"])


@router.get("/", response_model=PostListResponse)
def get_posts(
    page: int = Query(1, ge=1),
    cat: Optional[str] = Query(None),
    db: DBSession = Depends(get_db),
):
    service = PostService(db)
    return service.get_posts(page=page, cat=cat)


@router.get("/featured", response_model=Optional[PostResponse])
def get_featured_post(db: DBSession = Depends(get_db)):
    service = PostService(db)
    post = service.get_featured_post()
    if not post:
        raise HTTPException(status_code=404, detail="No posts found")
    return post


@router.get("/popular", response_model=list[PostResponse])
def get_popular_posts(db: DBSession = Depends(get_db)):
    service = PostService(db)
    return service.get_popular_posts()


@router.get("/{slug}", response_model=PostResponse)
def get_post_by_slug(slug: str, db: DBSession = Depends(get_db)):
    service = PostService(db)
    post = service.get_post_by_slug(slug)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@router.post("/", response_model=PostResponse, status_code=201)
def create_post(
    body: PostCreate,
    user_email: str = Query(..., description="Authenticated user email"),
    db: DBSession = Depends(get_db),
):
    """Create a new post. In production, user_email would come from auth middleware."""
    service = PostService(db)
    return service.create_post(
        user_email=user_email,
        slug=body.slug,
        title=body.title,
        desc=body.desc,
        cat_slug=body.cat_slug,
        img=body.img,
    )

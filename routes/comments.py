from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session as DBSession

from core.database import get_db
from schemas.comment import CommentCreate, CommentResponse
from services.comment_service import CommentService

router = APIRouter(prefix="/api/comments", tags=["comments"])


@router.get("/", response_model=list[CommentResponse])
def get_comments(
    post_slug: Optional[str] = Query(None, alias="postSlug"),
    db: DBSession = Depends(get_db),
):
    service = CommentService(db)
    return service.get_comments(post_slug=post_slug)


@router.post("/", response_model=CommentResponse, status_code=201)
def create_comment(
    body: CommentCreate,
    user_email: str = Query(..., description="Authenticated user email"),
    db: DBSession = Depends(get_db),
):
    """Create a new comment. In production, user_email would come from auth middleware."""
    service = CommentService(db)
    return service.create_comment(
        user_email=user_email,
        desc=body.desc,
        post_slug=body.post_slug,
    )

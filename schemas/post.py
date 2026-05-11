from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from schemas.user import UserResponse


class PostBase(BaseModel):
    slug: str
    title: str
    desc: str
    img: Optional[str] = None
    cat_slug: str


class PostCreate(BaseModel):
    slug: str
    title: str
    desc: str
    img: Optional[str] = None
    cat_slug: str


class PostResponse(PostBase):
    id: str
    created_at: datetime
    views: int
    user_email: str
    user: Optional[UserResponse] = None

    model_config = {"from_attributes": True}


class PostListResponse(BaseModel):
    posts: list[PostResponse]
    count: int

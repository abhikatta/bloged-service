from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from schemas.user import UserResponse


class CommentBase(BaseModel):
    desc: str
    post_slug: str


class CommentCreate(BaseModel):
    desc: str
    post_slug: str


class CommentResponse(CommentBase):
    id: str
    created_at: datetime
    user_email: str
    user: Optional[UserResponse] = None

    model_config = {"from_attributes": True}

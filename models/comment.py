import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship

from core.database import Base


class Comment(Base):
    __tablename__ = "comments"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    desc = Column(Text, nullable=False)
    user_email = Column(String, ForeignKey("users.email"), nullable=False)
    post_slug = Column(String, ForeignKey("posts.slug"), nullable=False)

    # relationships
    user = relationship("User", back_populates="comments")
    post = relationship("Post", back_populates="comments")

import uuid
from datetime import datetime

from sqlalchemy import Column, String, Integer, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship

from core.database import Base


class Post(Base):
    __tablename__ = "posts"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    slug = Column(String, unique=True, nullable=False, index=True)
    title = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    desc = Column(Text, nullable=False)
    img = Column(String, nullable=True)
    views = Column(Integer, default=0, nullable=False)
    cat_slug = Column(String, ForeignKey("categories.slug"), nullable=False)
    user_email = Column(String, ForeignKey("users.email"), nullable=False)

    # relationships
    category = relationship("Category", back_populates="posts")
    user = relationship("User", back_populates="posts")
    comments = relationship("Comment", back_populates="post", cascade="all, delete-orphan")

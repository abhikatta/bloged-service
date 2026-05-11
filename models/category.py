from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from core.database import Base


class Category(Base):
    __tablename__ = "categories"

    id = Column(String, primary_key=True)
    slug = Column(String, unique=True, nullable=False, index=True)
    title = Column(String, nullable=False)
    img = Column(String, nullable=True)

    # relationships
    posts = relationship("Post", back_populates="category")

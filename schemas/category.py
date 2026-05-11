from pydantic.main import BaseModel
from typing import Optional


class CategoryBase(BaseModel):
    slug: str
    title: str
    img: Optional[str] = None


class CategoryResponse(CategoryBase):
    id: str

    model_config = {"from_attributes": True}

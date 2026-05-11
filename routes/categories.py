from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session as DBSession

from core.database import get_db
from schemas.category import CategoryResponse
from services.category_service import CategoryService

router = APIRouter(prefix="/api/categories", tags=["categories"])


@router.get("/", response_model=list[CategoryResponse])
def get_categories(db: DBSession = Depends(get_db)):
    service = CategoryService(db)
    return service.get_all()

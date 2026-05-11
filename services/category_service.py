from sqlalchemy.orm import Session

from models.category import Category


class CategoryService:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> list[Category]:
        return self.db.query(Category).all()

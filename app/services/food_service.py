from sqlalchemy.orm import Session
from app.models.entities import FoodItem

def list_foods_logic(db: Session):
    return db.query(FoodItem).all()
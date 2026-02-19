from pydantic import BaseModel
from typing import List

class FoodItemResponse(BaseModel):
    id: int
    name: str
    price: float

    class Config:
        orm_mode = True

class FoodListResponse(BaseModel):
    __root__: List[FoodItemResponse]
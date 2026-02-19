from pydantic import BaseModel, EmailStr
from typing import List

class OrderItem(BaseModel):
    food_id: int
    quantity: int

class OrderRequest(BaseModel):
    user_email: EmailStr
    items: List[OrderItem]

class OrderResponse(BaseModel):
    id: int
    user_email: EmailStr
    items: List[OrderItem]
    message: str
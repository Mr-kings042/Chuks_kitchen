from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List
from app.schemas.user import UserSignupRequest, UserSignupResponse, OTPVerificationRequest, OTPVerificationResponse, APIResponse
from app.schemas.order import OrderRequest
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.models.entities import User, FoodItem, Order, OrderItem
from app.services.user_service import signup_logic, verify_otp_logic
from app.services.food_service import list_foods_logic
from app.services.order_service import create_order_logic

router = APIRouter()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#  signup flow to support email or phone number
@router.post("/signup", response_model=APIResponse)
def signup(user: UserSignupRequest, db: Session = Depends(get_db)):
    message = signup_logic(user, db)
    return APIResponse(success=True, message=message)

@router.post("/verify", response_model=APIResponse)
def verify_otp(data: OTPVerificationRequest, db: Session = Depends(get_db)):
    message = verify_otp_logic(data, db)
    return APIResponse(success=True, message=message)

# List Foods
@router.get("/foods", response_model=APIResponse)
def list_foods(db: Session = Depends(get_db)):
    food_items = list_foods_logic(db)
    return APIResponse(success=True, message="Food items retrieved successfully", data=food_items)


@router.post("/orders", response_model=APIResponse)
def create_order(order: OrderRequest, db: Session = Depends(get_db)):
    order_data = create_order_logic(order, db)
    return APIResponse(success=True, message="Order created successfully", data=order_data)
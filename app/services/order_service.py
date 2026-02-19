from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.entities import User, FoodItem, Order, OrderItem
from app.schemas.order import OrderRequest

def create_order_logic(order: OrderRequest, db: Session):
    print(f"Creating order for user_email: {order.user_email}")  # Debug log
    # Extract food_ids from items
    food_ids = [item.food_id for item in order.items]
    print(f"Food IDs: {food_ids}")  # Debug log
    # Debug log to check if user exists
    print(f"Querying user with email: {order.user_email}")
    
    # Normalize email to lowercase before querying
    normalized_email = order.user_email.lower()
    user = db.query(User).filter(User.email == normalized_email).first()
    
    # Debug log to print all users in the database
    all_users = db.query(User).all()
    print(f"All users in the database: {all_users}")
    
    print(f"User query result: {user}")
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    order_items = db.query(FoodItem).filter(FoodItem.id.in_(food_ids)).all()
    if not order_items:
        raise HTTPException(status_code=400, detail="Invalid food items")
    new_order = Order(user_id=user.id)
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    for item in order_items:
        order_item = OrderItem(order_id=new_order.id, food_item_id=item.id)
        db.add(order_item)
    db.commit()
    return {"id": new_order.id, "items": order_items}
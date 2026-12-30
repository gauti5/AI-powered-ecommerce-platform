

from fastapi import APIRouter
from backend.database import orders_collection
from backend.models import Order

router=APIRouter(prefix="/orders", tags=["Orders"])

@router.post("")
def place_order(order: Order):
    """Place a new order for a user"""
    order_data=order.model_dump() if hasattr(order, "model_dump") else order.dict()
    orders_collection.insert_one(order_data)
    return {"messages": "Order placed successfully"}
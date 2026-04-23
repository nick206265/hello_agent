from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()

class Item(BaseModel):
    name: str
    description: str = None
    price: float
    tax: float = None

class ResponseMessage(BaseModel):
    message: str
    item: Item

@router.get("/")
async def read_root():
    return {"message": "Welcome to the API!"}

@router.post("/items/", response_model=ResponseMessage)
async def create_item(item: Item):
    """Create a new item"""
    return ResponseMessage(
        message="Item created successfully",
        item=item
    )

@router.get("/items/", response_model=List[Item])
async def get_items():
    """Get all items"""
    return [
        Item(name="Sample Item 1", description="A sample item", price=10.5, tax=1.5),
        Item(name="Sample Item 2", description="Another sample item", price=20.0, tax=2.0)
    ]
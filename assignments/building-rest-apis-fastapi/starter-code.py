from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

# Define a Pydantic model for Item
class Item(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price: float
    category: str

# In-memory storage for items
items = []

# Task 1: Set Up FastAPI Application
@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI assignment!"}

# Task 2: Create Item Management Endpoints
@app.get("/items")
def get_items():
    # Return the list of items
    pass

@app.post("/items")
def create_item(item: Item):
    # Add the new item to the list
    # Return the created item
    pass

@app.get("/items/{item_id}")
def get_item(item_id: int):
    # Find and return the item with the given ID
    # Return appropriate error if not found
    pass

# Task 3: Add Query Parameters and Validation
@app.get("/items/search")
def search_items(category: Optional[str] = None, min_price: Optional[float] = None, max_price: Optional[float] = None):
    # Filter items based on query parameters
    # Return filtered list
    pass
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# Request Model
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float


# Root Endpoint
@app.get("/")
def read_root():
    return {"message": "DevOps Agent API is running 🚀"}


# Health Check
@app.get("/health")
def health_check():
    return {"status": "healthy"}


# POST Endpoint
@app.post("/items")
def create_item(item: Item):
    return {
        "message": "Item created successfully",
        "data": item
    }


# GET Endpoint with param
@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {
        "item_id": item_id,
        "name": f"Sample Item {item_id}"
    }

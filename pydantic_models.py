# Pydantic Models

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from fastapi.testclient import TestClient

# Create app
app = FastAPI()

# Pydantic model
class Item(BaseModel):
  name: str
  price: float
  description: Optional[str] = None

# In-memory storage
items = []

# Create item
@app.post("/items", status_code=201)
def create_item(item: Item):
  items.append(item.model_dump())
  return {"message": "Item created", "item": item.model_dump()}

# List all items
@app.get("/items")
def list_items():
  return {"items": items, "count": len(items)}

# Get item by index
@app.get("/items/{item_id}")
def get_item(item_id: int):
  if item_id < 0 or item_id >= len(items):
    raise HTTPException(status_code=404, detail="Item not found")
  return items[item_id]

# === Test with TestClient ===
client = TestClient(app)

print("=== POST /items (Laptop) ===")
r = client.post("/items", json={"name": "Laptop", "price": 999.99, "description": "Gaming laptop"})
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== POST /items (Coffee Mug) ===")
r = client.post("/items", json={"name": "Coffee Mug", "price": 12.50})
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== GET /items ===")
r = client.get("/items")
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== GET /items/0 ===")
r = client.get("/items/0")
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== GET /items/99 (404) ===")
r = client.get("/items/99")
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== POST /items (invalid - missing price) ===")
r = client.post("/items", json={"name": "Broken"})
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

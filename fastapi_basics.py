# FastAPI Basics

from fastapi import FastAPI
from fastapi.testclient import TestClient

# Create app
app = FastAPI()

# User data
users = {
  1: {"name": "Alice", "email": "alice@acme.com"},
  2: {"name": "Bob", "email": "bob@globex.com"},
  3: {"name": "Charlie", "email": "charlie@initech.com"},
}

# Root endpoint
@app.get("/")
def root():
  return {"message": "Welcome to the API", "version": "1.0"}

# Path parameter
@app.get("/users/{user_id}")
def get_user(user_id: int):
  if user_id in users:
    return users[user_id]
  return {"error": "User not found"}

# Query parameters
@app.get("/search")
def search(q: str, limit: int = 5):
  results = [u for u in users.values() if q.lower() in u["name"].lower()]
  return {"query": q, "limit": limit, "results": results[:limit]}

# === Test with TestClient ===
client = TestClient(app)

print("=== GET / ===")
r = client.get("/")
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== GET /users/1 ===")
r = client.get("/users/1")
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== GET /users/99 ===")
r = client.get("/users/99")
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== GET /search?q=ali&limit=2 ===")
r = client.get("/search?q=ali&limit=2")
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

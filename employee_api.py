# Employee API

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from fastapi.testclient import TestClient

# Create app
app = FastAPI()

# Pydantic model
class Employee(BaseModel):
  name: str
  dept: str
  email: str
  role: Optional[str] = "Staff"

# In-memory storage
employees = {}
next_id = 1

# Create employee
@app.post("/employees", status_code=201)
async def create_employee(emp: Employee):
  global next_id
  employees[next_id] = emp.model_dump()
  employees[next_id]["id"] = next_id
  result = employees[next_id]
  next_id += 1
  return result

# List all employees
@app.get("/employees")
async def list_employees():
  return {"employees": list(employees.values()), "count": len(employees)}

# Get employee by ID
@app.get("/employees/{emp_id}")
async def get_employee(emp_id: int):
  if emp_id not in employees:
    raise HTTPException(status_code=404, detail="Employee not found")
  return employees[emp_id]

# Update employee
@app.put("/employees/{emp_id}")
async def update_employee(emp_id: int, emp: Employee):
  if emp_id not in employees:
    raise HTTPException(status_code=404, detail="Employee not found")
  employees[emp_id] = emp.model_dump()
  employees[emp_id]["id"] = emp_id
  return {"message": "Updated", "employee": employees[emp_id]}

# Delete employee
@app.delete("/employees/{emp_id}")
async def delete_employee(emp_id: int):
  if emp_id not in employees:
    raise HTTPException(status_code=404, detail="Employee not found")
  removed = employees.pop(emp_id)
  return {"message": "Deleted", "employee": removed}

# === Test with TestClient ===
client = TestClient(app)

print("=== POST /employees (Alice) ===")
r = client.post("/employees", json={"name": "Alice", "dept": "Engineering", "email": "alice@acme.com", "role": "Lead"})
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== POST /employees (Bob) ===")
r = client.post("/employees", json={"name": "Bob", "dept": "Marketing", "email": "bob@globex.com"})
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== GET /employees ===")
r = client.get("/employees")
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== PUT /employees/1 (promote Alice) ===")
r = client.put("/employees/1", json={"name": "Alice", "dept": "Engineering", "email": "alice@acme.com", "role": "Director"})
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== DELETE /employees/2 (remove Bob) ===")
r = client.delete("/employees/2")
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== GET /employees (after changes) ===")
r = client.get("/employees")
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

print("\n=== GET /employees/2 (404) ===")
r = client.get("/employees/2")
print(f"Status: {r.status_code}")
print(f"Body: {r.json()}")

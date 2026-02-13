# Python FastAPI Basics

Source code for **Python Tutorial for Beginners #38 - FastAPI Basics**.

## Files

| File | Description |
|------|-------------|
| `fastapi_basics.py` | GET endpoints with path and query parameters |
| `pydantic_models.py` | POST requests with Pydantic validation and HTTPException |
| `employee_api.py` | Full CRUD API with async endpoints |

## Setup

```bash
pip install fastapi httpx
```

## Running

Each file is self-contained and uses `TestClient` (no server needed):

```bash
python3 fastapi_basics.py
python3 pydantic_models.py
python3 employee_api.py
```

## Topics Covered

- Creating a FastAPI application with decorators
- GET endpoints with path and query parameters
- Pydantic BaseModel for request validation
- POST requests with JSON bodies
- HTTPException for error responses (404, 422)
- Async endpoints with `async def`
- Full CRUD (Create, Read, Update, Delete)
- Testing with TestClient

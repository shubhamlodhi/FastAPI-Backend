# Import APIRouter for grouping endpoints
from fastapi import APIRouter, HTTPException

# Import our Pydantic User model
from app.models.user import User

# Import our fake auth function (business logic)
from app.services.auth_service import fake_authenticate

# Create a router instance for v1 endpoints
router = APIRouter()

# Health check endpoint: GET /api/v1/ping
@router.get("/ping")
def ping():
    # Returns simple JSON to confirm backend is alive
    return {"message": "pong 🏓"}

# Create user endpoint: POST /api/v1/users
@router.post("/users", response_model=User)
def create_user(user: User):
    # For now, just echo back the user data (later → save to DB)
    return user

# Login endpoint: POST /api/v1/login?username=...&password=...
@router.post("/login")
def login(username: str, password: str):
    # Use fake_authenticate function to validate credentials
    if not fake_authenticate(username, password):
        # If invalid, raise a 401 Unauthorized error
        raise HTTPException(status_code=401, detail="Invalid credentials")
    # If valid, return success message
    return {"message": "Login successful ✅", "username": username}

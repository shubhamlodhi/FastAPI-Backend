# Import Pydantic BaseModel and EmailStr validator
from pydantic import BaseModel, EmailStr

# Define a User schema for request/response validation
class User(BaseModel):
    id: int              # User ID must be integer
    name: str            # Name as a string
    email: EmailStr      # Valid email format enforced

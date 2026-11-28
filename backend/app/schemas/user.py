from pydantic import BaseModel

# Pydantic Models for data validation

class UserCreate(BaseModel):
    username: str
    password: str
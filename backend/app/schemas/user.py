from pydantic import BaseModel

# Pydantic Models for data validation

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    
class UserResponse(BaseModel):
    username: str
    email: str | None = None
    
class UserInDb(UserResponse):
    hashed_passwort : str
    
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: str | None = None
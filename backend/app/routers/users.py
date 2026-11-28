from fastapi import APIRouter, Depends
from app.schemas.user import UserResponse
from app.models.user import User
from app.services.auth_handler import get_current_active_user 

router = APIRouter()

# read_user_me only to get information about the user currently logged in (authenticated)

@router.get("/users/me", response_model=UserResponse)
def get_user_logged_in(current_user: User = Depends(get_current_active_user)):
    return current_user


 
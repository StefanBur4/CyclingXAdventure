from sqlalchemy.orm import Session
from app.models.user import User
from backend.app.schemas.user import UserCreate
from core.security import hash_password

def create_user(db: Session, user: UserCreate):
    # Create a new user instance
    db_user = User(username=user.username, password_hash=hash_password(user.password))
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


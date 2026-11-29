from fastapi import APIRouter, Depends
from app.dependencies import get_db
from sqlalchemy.orm import Session

from app.schemas.car import CarCreate, CarResponse
from app.services.car_service import create_car, get_all_cars_for_user_id, get_car_by_id
from app.services.auth_handler import get_current_active_user
from app.models.user import User

router = APIRouter()

@router.post("/car", response_model=CarResponse)
def register_car(car: CarCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    return create_car(db, car, current_user)
   
@router.get("/car", response_model=list[CarResponse])
def list_cars(db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    return get_all_cars_for_user_id(db, current_user)
    
@router.get("/car/{car_id}", response_model=CarResponse)
def get_selected_car(car_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    return get_car_by_id(db, car_id, current_user)



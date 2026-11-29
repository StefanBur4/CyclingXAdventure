from app.models.car import Car
from app.schemas.car import CarCreate, CarResponse
from app.models.user import User
from fastapi import APIRouter, Depends
from app.services.auth_handler import get_current_active_user

def create_car(db, car: CarCreate, current_user: User):

    db_car = Car(name=car.name, 
                 user_id=current_user.id,
                 average_consumption_per_100=car.average_consumption_per_100, 
                 type_of_fuel=car.type_of_fuel
    )
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car

def get_all_cars_for_user_id(db, current_user: User):
    return db.query(Car).filter(Car.user_id == current_user.id).all()

def get_car_by_id(db, car_id: int, current_user: User = Depends(get_current_active_user)):
    return db.query(Car).filter(Car.id == car_id, Car.user_id == current_user.id).first()
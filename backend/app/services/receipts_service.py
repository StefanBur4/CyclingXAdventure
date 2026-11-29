from app.models.car import Car
from app.schemas.car import CarCreate
from app.models.user import User
from app.models.car import Car
from app.models.receipt import Receipt
from app.schemas.receipts import ReceiptCreate
from app.enums.enums import FuelType

def create_receipts_fact(db, user: User, car: Car, receipt: ReceiptCreate):
    db_receipt = Receipt(
        user_id=user.id,
        car_id=car.id,
        amount_of_fuel=receipt.amount_of_fuel,
        price_per_liter=receipt.price_per_liter,
        total_price=receipt.total_price,
        foot_print_inCo2=calculate_co2_footprint(car, receipt.amount_of_fuel)
    )
    db.add(db_receipt)
    db.commit()
    db.refresh(db_receipt)
    return db_receipt

def calculate_co2_footprint(car: Car, amount_of_fuel: float):
    # Define CO2 emission factors for different fuel types (in kg CO2 per liter)
    
    co2_emission_factors = {
        FuelType.BENZIN_E10: 2.31,  # kg CO2 per liter of petrol
        FuelType.BENZIN_E5: 2.31,   # kg CO2 per liter of petrol
        FuelType.DIESEL: 2.68,      # kg CO2 per liter of diesel
        FuelType.ELECTRIC: 0.0,      # kg CO2 per liter of electricity (assuming zero emissions for simplicity)
    }

    emission_factor = co2_emission_factors.get(car.type_of_fuel, 0.0)
    
    co2_footprint = amount_of_fuel * emission_factor
    
    return co2_footprint

def get_all_receipts_for_user_id(db, current_user: User):
    return db.query(Receipt).filter(Receipt.user_id == current_user.id).all()
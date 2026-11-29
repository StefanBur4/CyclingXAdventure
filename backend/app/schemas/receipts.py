from pydantic import BaseModel, ConfigDict
from app.schemas.car import CarResponse

class ReceiptCreate(BaseModel):
    
    amount_of_fuel : float
    price_per_liter : float
    total_price : float

class ReceiptResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : int 
    amount_of_fuel : float
    price_per_liter : float
    total_price : float
    footprint_inCo2 : float
    
    

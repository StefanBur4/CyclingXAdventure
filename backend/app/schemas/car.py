from pydantic import BaseModel, ConfigDict
from app.enums.enums import FuelType

class CarCreate(BaseModel):
    name : str
    average_consumption_per_100 : float
    type_of_fuel : FuelType
    
class CarResponse(BaseModel):
    # model_config = ConfigDict(from_attributes=True)
    name : str
    average_consumption_per_100 : float
    type_of_fuel : FuelType
    
    class Config:
        orm_mode = True

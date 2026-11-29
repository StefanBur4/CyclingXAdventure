from enum import Enum

class FuelType(str, Enum):
    DIESEL = "Diesel"
    BENZIN_E10 = "Benzin E10"
    BENZIN_E5 = "Benzin E5"
    ELECTRIC = "Electric"

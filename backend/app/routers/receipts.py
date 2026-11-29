from fastapi import APIRouter, Depends
from app.dependencies import get_db
from sqlalchemy.orm import Session

from app.schemas.car import CarCreate, CarResponse
from app.services.auth_handler import get_current_active_user
from app.services.car_service import get_car_by_id
from app.services.receipts_service import create_receipts_fact, get_all_receipts_for_user_id
from app.models.user import User
from app.models.car import Car
from app.schemas.receipts import ReceiptCreate, ReceiptResponse

router = APIRouter()

@router.post("/receipts", response_model=ReceiptResponse)
def register_receipt(receipt: ReceiptCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user), 
                    current_car: Car = Depends(get_car_by_id)):
    return create_receipts_fact(db, current_user, current_car, receipt)
    
@router.get("/receipts", response_model=list[ReceiptResponse])
def get_all_receipts(db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    return get_all_receipts_for_user_id(db, current_user)
    
    
from typing import TYPE_CHECKING
from sqlalchemy import Column, Integer, String, Boolean
from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, Float, JSON, Boolean
from datetime import datetime, UTC
from sqlalchemy import Enum as SqlEnum

if TYPE_CHECKING:
    from .user import User
    from .car import Car
    
    
class Receipt(Base):
    __tablename__ = "fact_receipts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    car_id: Mapped[int] = mapped_column(ForeignKey("cars.id", ondelete="CASCADE"), nullable=False)
    
    date_of_refuel: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(UTC),nullable=False)
    amount_of_fuel: Mapped[float] = mapped_column(Float, nullable=False)  # Amount of fuel in liters
    price_per_liter: Mapped[float] = mapped_column(Float, nullable=False)  # Price per liter
    total_price: Mapped[float] = mapped_column(Float, nullable=False)  # Total price of the refuel
    
    foot_print_inCo2: Mapped[float] = mapped_column(Float, nullable=True)  # CO2 footprint in kg
    
    user: Mapped["User"] = relationship(back_populates="receipts")
    car: Mapped["Car"] = relationship(back_populates="receipts")
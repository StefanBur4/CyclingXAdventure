from typing import TYPE_CHECKING
from sqlalchemy import Column, Integer, String, Boolean
from app.db.base import Base
from app.enums.enums import FuelType
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, Float, JSON, Boolean
from datetime import datetime, UTC
from sqlalchemy import Enum as SqlEnum

if TYPE_CHECKING:
    from .user import User
    from .receipt import Receipt
   
class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    name = Column(String, index=True)
    average_consumption_per_100 = Column(Float, nullable=False)  # Average consumption per 100 km
    type_of_fuel : Mapped[FuelType] = mapped_column(SqlEnum(FuelType), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(UTC),nullable=False)
    user: Mapped["User"] = relationship(back_populates="cars")
    receipts: Mapped[list["Receipt"]] = relationship(back_populates="car", cascade="all, delete-orphan")

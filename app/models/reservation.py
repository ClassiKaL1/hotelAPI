import enum
from datetime import datetime
from decimal import Decimal

from sqlalchemy import String, Date, DateTime, Numeric, ForeignKey, Enum as SqlEnum, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.database import Base

class ReservationStatus(enum.Enum):
    ACTIVE = "ACTIVE"
    CANCELLED = "CANCELLED"

class Reservation(Base):
    __tablename__= "reservations"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"), nullable=False)
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotels.id"), nullable=False)
    check_in: Mapped[datetime] = mapped_column(Date, nullable=False)
    check_out: Mapped[datetime] = mapped_column(Date, nullable=False)
    total_price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)

    status: Mapped[ReservationStatus] = mapped_column(SqlEnum(ReservationStatus), nullable=False, default=ReservationStatus.ACTIVE)
    created_date: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)
    updated_date: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    customer: Mapped["Customer"] = relationship("Customer", back_populates="reservations")
    hotel: Mapped["Hotel"] = relationship("Hotel", back_populates="reservations")

    __table_args__ = (
        CheckConstraint("check_out > check_in", name="check_dates"), ## Business Rules: check-out date must be after check-in date
        CheckConstraint("total_price >= 0", name="check_total_price"), ## Business Rules: total price must be non-negative
    )
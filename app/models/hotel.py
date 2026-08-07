from datetime import datetime

from sqlalchemy import String, Integer, CheckConstraint, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.database import Base

class Hotel(Base):
    __tablename__ = "hotels"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    city: Mapped[str] = mapped_column(String(100), nullable=False)
    stars: Mapped[int] = mapped_column(Integer, CheckConstraint("stars >= 1 AND stars <= 5"), nullable=False)
    created_date: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)
    updated_date: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    reservations: Mapped[list["Reservation"]] = relationship("Reservation", back_populates="hotel", cascade="all, delete-orphan")

    __table_args__ = (
        CheckConstraint("stars >= 1 AND stars <= 5", name="check_stars"), 
    ) ## Business Rules: stars must be between 1 and 5
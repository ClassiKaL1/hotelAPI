from datetime import datetime

from sqlalchemy import String, Integer, CheckConstraint, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.database import Base


class Customer(Base):
    __tablename__= "customers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(150), nullable=False)
    last_name: Mapped[str] = mapped_column(String(150), nullable=False)
    email: Mapped[str] = mapped_column(String(150), nullable=False, unique=True) ## Business Rule: cannot have two customers with the same email
    created_date: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)
    updated_date: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    reservations : Mapped[list["Reservation"]] = relationship("Reservation", back_populates="customer", cascade="all, delete-orphan")
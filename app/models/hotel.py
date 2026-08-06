from sqlalchemy import String, Integer, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Hotel(Base):
    __tablename__ = "hotels"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    city: Mapped[str] = mapped_column(String(100), nullable=False)
    stars: Mapped[int] = mapped_column(Integer, CheckConstraint("stars >= 1 AND stars <= 5"), nullable=False)

    reservations: Mapped[list["Reservation"]] = relationship("Reservation", back_populates="hotel", cascade="all, delete-orphan")

    __table_args__ = (
        CheckConstraint("stars >= 1 AND stars <= 5", name="check_stars"), 
    ) ## Business Rules: stars must be between 1 and 5
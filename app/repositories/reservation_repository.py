from datetime import date

from sqlalchemy import select, or_
from sqlalchemy.orm import Session

from app.models.reservation import Reservation, ReservationStatus
from app.models.customer import Customer
from app.models.hotel import Hotel

class ReservationRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, reservation: Reservation) -> Reservation:
        self.db.add(reservation)
        self.db.commit()
        self.db.refresh(reservation)
        return reservation

    def get_by_id(self, reservation_id: int) -> Reservation | None:
        return self.db.get(Reservation, reservation_id)

    def get_all(self) -> list[Reservation]:
        return list(self.db.scalars(select(Reservation)).all())

    def get_active_for_customer(self, customer_id: int) -> list[Reservation]:
        stmt = select(Reservation).where(
            Reservation.customer_id == customer_id,
            Reservation.status == ReservationStatus.ACTIVE,
        )
        return list(self.db.scalars(stmt).all())

    def cancel(self, reservation: Reservation) -> Reservation:
        reservation.status = ReservationStatus.CANCELLED
        self.db.commit()
        self.db.refresh(reservation)
        return reservation

    def search(
        self,
        hotel_name: str | None = None,
        customer_name: str | None = None,
        city: str | None = None,
        status: ReservationStatus | None = None,
        check_in: date | None = None,
        check_out: date | None = None,
        ) -> list[Reservation]:
        stmt = select(Reservation)

        if hotel_name or city:
            stmt = stmt.join(Reservation.hotel)
        if customer_name:
            stmt = stmt.join(Reservation.customer)

        if hotel_name:
            stmt = stmt.where(Hotel.name.ilike(f"%{hotel_name}%"))
        if city:
            stmt = stmt.where(Hotel.city.ilike(f"%{city}%"))
        if customer_name:
            pattern = f"%{customer_name}%"
            stmt = stmt.where(
                or_(Customer.first_name.ilike(pattern), Customer.last_name.ilike(pattern))
            )
        if status:
            stmt = stmt.where(Reservation.status == status)
        if check_in:
            stmt = stmt.where(Reservation.check_in >= check_in)
        if check_out:
            stmt = stmt.where(Reservation.check_out <= check_out)

        return list(self.db.scalars(stmt).all())
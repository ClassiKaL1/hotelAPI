from datetime import date

from app.models.reservation import Reservation, ReservationStatus
from app.repositories.customer_repository import CustomerRepository
from app.repositories.hotel_repository import HotelRepository
from app.repositories.reservation_repository import ReservationRepository
from app.schemas.reservation import ReservationCreate
from app.services.exception import NotFoundError, ValidationError


class ReservationService:
    def __init__(
        self,
        repository: ReservationRepository,
        hotel_repository: HotelRepository,
        customer_repository: CustomerRepository,
    ):
        self.repository = repository
        self.hotel_repository = hotel_repository
        self.customer_repository = customer_repository

    def create_reservation(self, data: ReservationCreate) -> Reservation:
        if self.hotel_repository.get_by_id(data.hotel_id) is None:
            raise NotFoundError(f"Hotel with id {data.hotel_id} not found")

        if self.customer_repository.get_by_id(data.customer_id) is None:
            raise NotFoundError(f"Customer with id {data.customer_id} not found")

        for existing in self.repository.get_active_for_customer(data.customer_id):
            if self._overlaps(data.check_in, data.check_out, existing.check_in, existing.check_out):
                raise ValidationError(
                    f"Customer already has an active reservation overlapping "
                    f"{data.check_in} - {data.check_out}"
                )

        reservation = Reservation(
            hotel_id=data.hotel_id,
            customer_id=data.customer_id,
            check_in=data.check_in,
            check_out=data.check_out,
            total_price=data.total_price,
            status=ReservationStatus.ACTIVE,
        )
        return self.repository.create(reservation)

    def get_reservation(self, reservation_id: int) -> Reservation:
        reservation = self.repository.get_by_id(reservation_id)
        if reservation is None:
            raise NotFoundError(f"Reservation with id {reservation_id} not found")
        return reservation

    def list_reservations(self) -> list[Reservation]:
        return self.repository.get_all()

    def cancel_reservation(self, reservation_id: int) -> Reservation:
        reservation = self.get_reservation(reservation_id)
        if reservation.status == ReservationStatus.CANCELLED:
            raise ValidationError(f"Reservation {reservation_id} is already cancelled")
        return self.repository.cancel(reservation)

    @staticmethod
    def _overlaps(start_a: date, end_a: date, start_b: date, end_b: date) -> bool:
        return start_a < end_b and start_b < end_a

    def search_reservations(
        self,
        hotel_name: str | None = None,
        customer_name: str | None = None,
        city: str | None = None,
        status: ReservationStatus | None = None,
        check_in: date | None = None,
        check_out: date | None = None,
    ) -> list[Reservation]:
        return self.repository.search(
            hotel_name=hotel_name,
            customer_name=customer_name,
            city=city,
            status=status,
            check_in=check_in,
            check_out=check_out,
        )
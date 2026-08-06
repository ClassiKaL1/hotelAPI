from datetime import date
from decimal import Decimal
from unittest.mock import MagicMock

import pytest

from app.models.customer import Customer
from app.models.hotel import Hotel
from app.models.reservation import Reservation, ReservationStatus
from app.schemas.reservation import ReservationCreate
from app.services.exception import NotFoundError, ValidationError
from app.services.reservation_service import ReservationService


def make_service(hotel_exists=True, customer_exists=True, existing_reservations=None):
    reservation_repo = MagicMock()
    hotel_repo = MagicMock()
    customer_repo = MagicMock()

    hotel_repo.get_by_id.return_value = (
        Hotel(id=1, name="Hilton Athens", city="Athens", stars=5) if hotel_exists else None
    )
    customer_repo.get_by_id.return_value = (
        Customer(id=1, first_name="George", last_name="P", email="g@example.com") if customer_exists else None
    )
    reservation_repo.get_active_for_customer.return_value = existing_reservations or []

    service = ReservationService(reservation_repo, hotel_repo, customer_repo)
    return service, reservation_repo


def test_create_reservation_hotel_not_found_raises():
    service, reservation_repo = make_service(hotel_exists=False)

    payload = ReservationCreate(
        hotel_id=1, customer_id=1,
        check_in=date(2026, 8, 10), check_out=date(2026, 8, 15),
        total_price=Decimal("100.00"),
    )

    with pytest.raises(NotFoundError):
        service.create_reservation(payload)

    reservation_repo.create.assert_not_called()


def test_create_reservation_overlap_raises():
    existing = Reservation(
        id=1, hotel_id=1, customer_id=1,
        check_in=date(2026, 7, 10), check_out=date(2026, 7, 15),
        total_price=Decimal("100.00"), status=ReservationStatus.ACTIVE,
    )
    service, reservation_repo = make_service(existing_reservations=[existing])

    payload = ReservationCreate(
        hotel_id=1, customer_id=1,
        check_in=date(2026, 7, 12), check_out=date(2026, 7, 18),
        total_price=Decimal("100.00"),
    )

    with pytest.raises(ValidationError):
        service.create_reservation(payload)

    reservation_repo.create.assert_not_called()


def test_create_reservation_back_to_back_dates_succeeds():
    existing = Reservation(
        id=1, hotel_id=1, customer_id=1,
        check_in=date(2026, 7, 10), check_out=date(2026, 7, 15),
        total_price=Decimal("100.00"), status=ReservationStatus.ACTIVE,
    )
    service, reservation_repo = make_service(existing_reservations=[existing])
    reservation_repo.create.side_effect = lambda r: r

    payload = ReservationCreate(
        hotel_id=1, customer_id=1,
        check_in=date(2026, 7, 15), check_out=date(2026, 7, 20),
        total_price=Decimal("100.00"),
    )

    result = service.create_reservation(payload)

    assert result.status == ReservationStatus.ACTIVE
    reservation_repo.create.assert_called_once()


def test_cancel_already_cancelled_raises():
    reservation_repo = MagicMock()
    hotel_repo = MagicMock()
    customer_repo = MagicMock()
    reservation_repo.get_by_id.return_value = Reservation(
        id=1, hotel_id=1, customer_id=1,
        check_in=date(2026, 7, 10), check_out=date(2026, 7, 15),
        total_price=Decimal("100.00"), status=ReservationStatus.CANCELLED,
    )

    service = ReservationService(reservation_repo, hotel_repo, customer_repo)

    with pytest.raises(ValidationError):
        service.cancel_reservation(1)
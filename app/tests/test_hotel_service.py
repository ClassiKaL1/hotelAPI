from unittest.mock import MagicMock

import pytest

from app.models.hotel import Hotel
from app.schemas.hotel import HotelCreate
from app.services.exception import NotFoundError, ValidationError
from app.services.hotel_service import HotelService


def test_create_hotel_success():
    fake_repository = MagicMock()
    fake_repository.create.return_value = Hotel(id=1, name="Hilton Athens", city="Athens", stars=5)

    service = HotelService(fake_repository)
    result = service.create_hotel(HotelCreate(name="Hilton Athens", city="Athens", stars=5))

    assert result.id == 1
    assert result.name == "Hilton Athens"
    fake_repository.create.assert_called_once()


def test_get_hotel_not_found_raises():
    fake_repository = MagicMock()
    fake_repository.get_by_id.return_value = None

    service = HotelService(fake_repository)

    with pytest.raises(NotFoundError):
        service.get_hotel(999)


def test_delete_hotel_blocked_when_reservations_exist():
    fake_repository = MagicMock()
    hotel = Hotel(id=1, name="Hilton Athens", city="Athens", stars=5)
    hotel.reservations = [MagicMock()]
    fake_repository.get_by_id.return_value = hotel

    service = HotelService(fake_repository)

    with pytest.raises(ValidationError):
        service.delete_hotel(1)

    fake_repository.delete.assert_not_called()

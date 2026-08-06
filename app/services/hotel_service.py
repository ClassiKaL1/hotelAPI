from app.models.hotel import Hotel
from app.repositories.hotel_repository import HotelRepository
from app.schemas.hotel import HotelCreate, HotelUpdate
from app.services.exception import NotFoundError, ValidationError



class HotelService:
    def __init__(self, repository: HotelRepository):
        self.repository = repository

    def create_hotel(self, data: HotelCreate) -> Hotel:
        hotel = Hotel(name=data.name, city=data.city, stars=data.stars)
        return self.repository.create(hotel)

    def get_hotel(self, hotel_id: int) -> Hotel:
        hotel = self.repository.get_by_id(hotel_id)
        if hotel is None:
            raise NotFoundError(f"Hotel with id {hotel_id} not found")
        return hotel

    def list_hotels(self) -> list[Hotel]:
        return self.repository.get_all()

    def update_hotel(self, hotel_id: int, data: HotelUpdate) -> Hotel:
        hotel = self.get_hotel(hotel_id)
        hotel.name = data.name
        hotel.city = data.city
        hotel.stars = data.stars
        return self.repository.update(hotel)

    def delete_hotel(self, hotel_id: int) -> None:
        hotel = self.get_hotel(hotel_id)
        if hotel.reservations:
                    raise ValidationError(f"Cannot delete hotel with id {hotel_id} because it has reservations")
        self.repository.delete(hotel)
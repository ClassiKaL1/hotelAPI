from app.schemas.hotel import HotelCreate, HotelUpdate, HotelResponse
from app.schemas.customer import CustomerCreate, CustomerResponse
from app.schemas.reservation import ReservationCreate, ReservationResponse

__all__ = [
    "HotelCreate", "HotelUpdate", "HotelResponse",
    "CustomerCreate", "CustomerResponse",
    "ReservationCreate", "ReservationResponse",
]
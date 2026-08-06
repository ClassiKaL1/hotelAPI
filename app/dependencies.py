from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.hotel_repository import HotelRepository
from app.repositories.customer_repository import CustomerRepository
from app.repositories.reservation_repository import ReservationRepository
from app.services.hotel_service import HotelService
from app.services.customer_service import CustomerService
from app.services.reservation_service import ReservationService


def get_hotel_service(db: Session = Depends(get_db)) -> HotelService:
    return HotelService(HotelRepository(db))


def get_customer_service(db: Session = Depends(get_db)) -> CustomerService:
    return CustomerService(CustomerRepository(db))


def get_reservation_service(db: Session = Depends(get_db)) -> ReservationService:
    return ReservationService(
        ReservationRepository(db),
        HotelRepository(db),
        CustomerRepository(db),
    )
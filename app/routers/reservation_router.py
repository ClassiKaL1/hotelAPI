from fastapi import APIRouter, Depends, status, Query
from datetime import date

from app.dependencies import get_reservation_service
from app.schemas.reservation import ReservationCreate, ReservationResponse
from app.security import get_current_user
from app.services.reservation_service import ReservationService
from typing import Optional
from app.models.reservation import ReservationStatus

router = APIRouter(prefix="/reservations", tags=["Reservations"], dependencies=[Depends(get_current_user)])


@router.post("", response_model=ReservationResponse, status_code=status.HTTP_201_CREATED)
def create_reservation(payload: ReservationCreate, service: ReservationService = Depends(get_reservation_service)):
    return service.create_reservation(payload)


@router.get("", response_model=list[ReservationResponse])
def list_reservations(service: ReservationService = Depends(get_reservation_service)):
    return service.list_reservations()

@router.get("/search", response_model=list[ReservationResponse])
def search_reservations(
    hotelName: Optional[str] = Query(default=None),
    customerName: Optional[str] = Query(default=None),
    city: Optional[str] = Query(default=None),
    status: Optional[ReservationStatus] = Query(default=None),
    checkIn: Optional[date] = Query(default=None),
    checkOut: Optional[date] = Query(default=None),
    service: ReservationService = Depends(get_reservation_service),
):
    return service.search_reservations(
        hotel_name=hotelName,
        customer_name=customerName,
        city=city,
        status=status,
        check_in=checkIn,
        check_out=checkOut,
    )

@router.get("/{reservation_id}", response_model=ReservationResponse)
def get_reservation(reservation_id: int, service: ReservationService = Depends(get_reservation_service)):
    return service.get_reservation(reservation_id)


@router.delete("/{reservation_id}", response_model=ReservationResponse)
def cancel_reservation(reservation_id: int, service: ReservationService = Depends(get_reservation_service)):
    return service.cancel_reservation(reservation_id)
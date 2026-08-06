from fastapi import APIRouter, Depends, status

from app.dependencies import get_hotel_service
from app.schemas.hotel import HotelCreate, HotelUpdate, HotelResponse
from app.security import get_current_user
from app.services.hotel_service import HotelService

router = APIRouter(prefix="/hotels", tags=["Hotels"], dependencies=[Depends(get_current_user)])


@router.post("", response_model=HotelResponse, status_code=status.HTTP_201_CREATED)
def create_hotel(payload: HotelCreate, service: HotelService = Depends(get_hotel_service)):
    return service.create_hotel(payload)


@router.get("", response_model=list[HotelResponse])
def list_hotels(service: HotelService = Depends(get_hotel_service)):
    return service.list_hotels()


@router.get("/{hotel_id}", response_model=HotelResponse)
def get_hotel(hotel_id: int, service: HotelService = Depends(get_hotel_service)):
    return service.get_hotel(hotel_id)


@router.put("/{hotel_id}", response_model=HotelResponse)
def update_hotel(hotel_id: int, payload: HotelUpdate, service: HotelService = Depends(get_hotel_service)):
    return service.update_hotel(hotel_id, payload)


@router.delete("/{hotel_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_hotel(hotel_id: int, service: HotelService = Depends(get_hotel_service)):
    service.delete_hotel(hotel_id)
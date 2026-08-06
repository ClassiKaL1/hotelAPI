from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.hotel import Hotel


class HotelRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, hotel: Hotel) -> Hotel:
        self.db.add(hotel)
        self.db.commit()
        self.db.refresh(hotel)
        return hotel

    def get_by_id(self, hotel_id: int) -> Hotel | None:
        return self.db.get(Hotel, hotel_id)

    def get_all(self) -> list[Hotel]:
        return list(self.db.scalars(select(Hotel)).all())

    def update(self, hotel: Hotel) -> Hotel:
        self.db.commit()
        self.db.refresh(hotel)
        return hotel

    def delete(self, hotel: Hotel) -> None:
        self.db.delete(hotel)
        self.db.commit()
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, model_validator
from app.models.reservation import ReservationStatus

class ReservationCreate(BaseModel):
    hotel_id: int
    customer_id: int
    check_in: date
    check_out: date
    total_price: Decimal = Field(ge=0)

    @model_validator(mode="after")
    def check_dates(self):
        if self.check_out <= self.check_in:
            raise ValueError("check_out must be after check_in")
        return self


class ReservationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    hotel_id: int
    customer_id: int
    check_in: date
    check_out: date
    total_price: Decimal
    status: ReservationStatus
    created_date: datetime
    updated_date: datetime
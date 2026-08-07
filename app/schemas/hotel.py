from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

class HotelCreate(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    city: str = Field(min_length=1, max_length=100)
    stars: int = Field(ge=1, le=5)  # Business Rule: stars must be between 1 and 5 

class HotelUpdate(HotelCreate):
    pass

class HotelResponse(HotelCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    city: str
    stars: int
    created_date: datetime
    updated_date: datetime

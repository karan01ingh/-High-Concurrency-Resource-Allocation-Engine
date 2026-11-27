from pydantic import BaseModel

class BookingRequest(BaseModel):
    booking_count: int
    idempotency_key: str
    amount: float
    event_to:str
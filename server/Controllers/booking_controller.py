from Services.booking_service import create_booking_service,cancel_booking_service
from fastapi import Request
from Schemas.booking_schema import BookingRequest

async def create_booking(user_id: int, event_id: int, data: BookingRequest):
    return await create_booking_service(
        user_id,
        event_id,
        data.model_dump()
    )

async def cancel_booking(user_id: int, booking_id: int):
    return await cancel_booking_service(user_id, booking_id)
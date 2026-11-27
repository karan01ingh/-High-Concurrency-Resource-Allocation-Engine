from fastapi import APIRouter,Request
from Controllers.booking_controller import create_booking,cancel_booking
from Schemas.booking_schema import BookingRequest
router=APIRouter()

@router.post("/{event_id}")
async def create_booking_route(
    request: Request,
    event_id: int,
    data: BookingRequest
):
    user_id = request.state.user["userid"]

    return await create_booking(user_id, event_id, data)

@router.delete("/{booking_id}")
async def cancel_booking_route(request: Request, booking_id: int):
    user_id = request.state.user["userid"]
    return await cancel_booking(user_id, booking_id)
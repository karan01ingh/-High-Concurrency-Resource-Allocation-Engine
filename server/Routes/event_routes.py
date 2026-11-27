
from fastapi import APIRouter, Query,Request    

from Controllers.event_controller import (
    get_events,
    create_event,
    update_event,
    get_all_events,
    get_event_by_event_id,
)

from Schemas.event_schema import (
    GetEventByIdRequest,
    GetAllEventsRequest,
    GetEventsRequest,
    CreateEventRequest,
    UpdateEventRequest,
)

router = APIRouter()


# Get all events for a user
@router.post("/all_events")
async def get_all_events_route(
    request: Request,
    data: GetAllEventsRequest
):
    user_id = request.state.user["userid"]
    return await get_all_events(user_id, data)


# Get event by ID
@router.get("/{event_id}")
async def get_event_by_event_id_route(event_id: int):
    return await get_event_by_event_id(event_id)


# Create event
@router.post("/create-event")
async def create_event_route(
    request: Request,
    data: CreateEventRequest
):
    user_id = request.state.user["userid"]
    return await create_event(user_id, data)


# Update event
@router.put("/{event_id}")
async def update_event_route(
    event_id: int,
    data: UpdateEventRequest
):
    return await update_event(event_id, data)


# Get all events (admin)
@router.post("/")
async def get_events_route(data: GetEventsRequest):
    return await get_events(data)

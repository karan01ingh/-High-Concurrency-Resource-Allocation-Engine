
from Services.event_service import (
    get_event_by_event_id_service,
    create_event_service,
    update_event_service,
    get_all_events_service,
    get_events_service,
)

from Schemas.event_schema import (
    GetEventByIdRequest,
    GetAllEventsRequest,
    GetEventsRequest,
    CreateEventRequest,
    UpdateEventRequest,
)


# Get event by event_id
async def get_event_by_event_id(event_id: int):
    return await get_event_by_event_id_service(event_id)


# Create event
async def create_event(user_id: int, data: CreateEventRequest):
    return await create_event_service(user_id, data.event_data)


# Update event
async def update_event(event_id: int, data: UpdateEventRequest):
    return await update_event_service(event_id, data.event_data)


# Get all events belonging to a user
async def get_all_events(user_id: int, data: GetAllEventsRequest):
    return await get_all_events_service(
        user_id,
        data.search_value,
        data.filter_value,
        data.order_col,
        data.order_col_dir,
        data.limit,
        data.offset
    )


# Get all events (admin)
async def get_events(data: GetEventsRequest):
    return await get_events_service(
        data.search_value,
        data.filter_value,
        data.order_col,
        data.order_col_dir,
        data.limit,
        data.offset
    )

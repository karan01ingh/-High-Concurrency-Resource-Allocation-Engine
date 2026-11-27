
from pydantic import BaseModel
from typing import Any


class GetEventByIdRequest(BaseModel):
    search_value: str | None = None
    filter_value: Any = None
    order_col: str | None = None
    order_col_dir: str | None = None
    limit: int | None = None
    offset: int | None = None


class GetAllEventsRequest(BaseModel):
    search_value: str | None = None
    filter_value: Any = None
    order_col: str | None = None
    order_col_dir: str | None = None
    limit: int | None = None
    offset: int | None = None


class GetEventsRequest(BaseModel):
    search_value: str | None = None
    filter_value: Any = None
    order_col: str | None = None
    order_col_dir: str | None = None
    limit: int | None = None
    offset: int | None = None


class CreateEventRequest(BaseModel):
    event_data: dict


class UpdateEventRequest(BaseModel):
    event_data: dict

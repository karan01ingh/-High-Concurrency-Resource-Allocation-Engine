from pydantic import BaseModel

from pydantic import BaseModel
from typing import Any, Optional


class LoginRequest(BaseModel):
    email: str
    password: str



class UpdateUserRequest(BaseModel):
    user_data: dict


class CreateUserRequest(BaseModel):
    payload: dict
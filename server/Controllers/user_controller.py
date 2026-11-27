
from Services.user_service import (
    get_user_by_id_service,
    update_user_service,
    signup_service,
    signin_service,
    logout_service
)

from Schemas.user_schema import (
    LoginRequest,
    UpdateUserRequest,
    CreateUserRequest
)


# used to get user by id
async def get_user_by_id(user_id: int):
    return await get_user_by_id_service(user_id)


# used to update user by id
async def update_user(user_id: int, data: UpdateUserRequest):
    return await update_user_service(user_id, data.user_data)


# used to create user
async def create_user(data: CreateUserRequest):
    return await signup_service(data.payload)


# used to login user
async def login_user_controller(data: LoginRequest):
    body = {
        "email": data.email,
        "password": data.password
    }
    return await signin_service(body)


async def logout_user_controller():
    return await logout_service()
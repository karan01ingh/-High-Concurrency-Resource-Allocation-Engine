from fastapi import APIRouter, Request

from Schemas.user_schema import (
    LoginRequest,
    UpdateUserRequest,
    CreateUserRequest
)

from Controllers.user_controller import (
    get_user_by_id,
    update_user,
    create_user,
    login_user_controller,
    logout_user_controller
)

router = APIRouter()




@router.get("/me")
async def get_my_profile(request: Request):
    user_id = request.state.user["userid"]
    return await get_user_by_id(user_id)


@router.patch("/me")
async def update_my_profile(
    request: Request,
    data: UpdateUserRequest
):
    return await update_user(
        request.state.user["userid"],
        data
    )


@router.post("/signup")
async def create_user_route(data: CreateUserRequest):
    return await create_user(data)

@router.post("/logout")
async def logout_route():
    return await logout_user_controller()

@router.post("/signin")
async def login_user(data: LoginRequest):
    return await login_user_controller(data)
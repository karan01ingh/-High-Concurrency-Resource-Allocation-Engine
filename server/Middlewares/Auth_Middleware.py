
import os
import re
import jwt

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse


SECRET_KEY = os.getenv("JWT_SECRET_KEY")
ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")


# APIs accessible without authentication
PUBLIC_ROUTES = {
    # User APIs
    ("POST", r"/users/signup"),
    ("POST", r"/users/signin"),

    # Event APIs
    ("POST", r"/events/"),
    ("GET", r"/events/\d+"),

    # Swagger documentation
    ("GET", r"/docs"),
    ("GET", r"/openapi.json"),
    ("GET", r"/redoc"),
    ("GET", r"/docs/oauth2-redirect"),
}


# Role-based permissions
ROLE_PERMISSIONS = {

    "user": [
        # User profile
        ("GET", r"/users/me"),
        ("PATCH", r"/users/me"),
        ("POST", r"/users/logout"),
        # Booking APIs
        ("POST", r"/bookings/\d+"),
        ("DELETE", r"/bookings/\d+"),
    ],

    "organizer": [
        # User profile
        ("GET", r"/users/me"),
        ("PATCH", r"/users/me"),
        ("POST", r"/users/logout"),

        # User APIs
        ("POST", r"/users/all"),

        # Event APIs
        ("POST", r"/events/all_events"),
        ("POST", r"/events/create-event"),
        ("PUT", r"/events/\d+"),
    ],
}


class AuthMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        path = request.url.path
        method = request.method

        # Allow CORS preflight requests
        if method == "OPTIONS":
            return await call_next(request)

        # Check public routes
        is_public = any(
            method == allowed_method and re.fullmatch(pattern, path)
            for allowed_method, pattern in PUBLIC_ROUTES
        )

        if is_public:
            return await call_next(request)

        # Get JWT from HttpOnly cookie
        token = request.cookies.get("access_token")

        if not token:
            return JSONResponse(
                status_code=401,
                content={
                    "message": "Authorization token missing"
                }
            )

        try:
            # Decode JWT
            payload = jwt.decode(
                token,
                SECRET_KEY,
                algorithms=[ALGORITHM]
            )

            user_id = int(payload["sub"])
            role = payload["role"]

            # Validate role
            if role not in ("user", "organizer"):
                return JSONResponse(
                    status_code=403,
                    content={
                        "message": "Invalid user role"
                    }
                )

            # Store authenticated user information
            request.state.user = {
                "userid": user_id,
                "role": role
            }

        except jwt.ExpiredSignatureError:
            return JSONResponse(
                status_code=401,
                content={
                    "message": "Access token expired"
                }
            )

        except (jwt.InvalidTokenError, KeyError, ValueError):
            return JSONResponse(
                status_code=401,
                content={
                    "message": "Invalid access token"
                }
            )

        # Debug logs
        print("JWT USER ID:", user_id)
        print("JWT ROLE:", role)
        print("REQUEST METHOD:", method)
        print("REQUEST PATH:", path)

        # Check role-based permissions
        allowed = any(
            method == allowed_method and re.fullmatch(pattern, path)
            for allowed_method, pattern in ROLE_PERMISSIONS[role]
        )

        if not allowed:
            return JSONResponse(
                status_code=403,
                content={
                    "message": "You don't have permission to access this resource"
                }
            )

        return await call_next(request)

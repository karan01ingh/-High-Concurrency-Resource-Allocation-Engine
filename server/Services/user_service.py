from DB.db import DB
from custom_response.custom_response import custom_response
from datetime import date
import traceback
import psycopg
import bcrypt
import re
from utils.jwt import create_access_token
from fastapi.responses import JSONResponse

db = DB()

# have to send off set and limit from the front end for pagination , we r not adding conditiion for this


async def get_user_by_id_service(user_id):
    try:
        base_query = """SELECT CAST(userid AS TEXT) as userid,username,email,CAST(phonecontact AS TEXT) as phonecontact,to_char(created_at AT TIME ZONE 'Asia/Kolkata','YYYY-MM-DD HH12:MIAM') as created_at FROM users WHERE userid=%s"""
        params = (user_id,)
        result = await db.get_one(base_query, params)
        if result is None or len(result) == 0:
            return custom_response(
                status_code=404,
                message="User not Found",
                additional_response={"error": f"No user found with id: {user_id}"},
            )
        return custom_response(
            status_code=200,
            message="Successfully fetched user",
            additional_response={"data": result},
        )
    except Exception as e:
        print("Error in get_user_by_id_service:", str(e))
        traceback.print_exc()
        return custom_response(
            status_code=400,
            message="Internal Error in get_user_by_id_service",
            additional_response={"Error": str(e)},
        )

async def update_user_service(user_id, user_data):
    try:
        if user_id is None:
            return custom_response(
                status_code=400,
                message="User ID is required for updating user",
                additional_response={"error": "User ID is missing"},
            )
        print("Updating user with id:", user_data)
        print("Username:", user_data.get("username"))
        print("Email:", user_data.get("email"))
        print("Phone Contact:", user_data.get("phonecontact"))
        if not user_data:
            return custom_response(
                status_code=400,
                message="User data is required for updating user",
                additional_response={"error": "User data is missing"},
            )
        if (
            not user_data.get("username")
            or not user_data.get("email")
            or not user_data.get("phonecontact")
        ):
            return custom_response(
                status_code=400,
                message="Username, email, and phone contact are required for updating user",
                additional_response={
                    "error": "Username, email, or phone contact is missing"
                },
            )

        base_query = """UPDATE users SET username=%s,email=%s, phonecontact=%s, updated_at=NOW() WHERE userid=%s  RETURNING userid"""
        params = (
            user_data.get("username"),
            user_data.get("email"),
            user_data.get("phonecontact"),
            user_id,
        )
        result = await db.modify(base_query, params)
        if not result:
            return custom_response(
                status_code=404, message="Invalid userid", additional_response={}
            )

        return custom_response(
            status_code=200,
            message="Successfully updated user",
            additional_response={"data": user_data},
        )
    except Exception as e:
        print("Error in update_user_service:", str(e))
        traceback.print_exc()
        return custom_response(
            status_code=400,
            message="Internal Error in update_user_service",
            additional_response={"Error": str(e)},
        )

async def signup_service(user_data):
    try:
        if not user_data:
            return custom_response(
                status_code=404,
                message="User data is missing",
                additional_response={"error": "Please provide User data"},
            )

        if (
            not user_data.get("username")
            or not user_data.get("role")
            or not user_data.get("email")
            or not user_data.get("phonecontact")
            or not user_data.get("password")
        ):
            return custom_response(
                status_code=404,
                message="Mandatory Fields are missing",
                additional_response={"error": "Please provide all mandatory fields"},
            )

        if user_data.get("role") not in ("user", "organizer"):
            return custom_response(
                status_code=400,
                message="Invalid Role",
                additional_response={"error": "Invalid Role"},
            )

        if not re.fullmatch(
            r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
            user_data.get("email")
        ):
            return custom_response(
                status_code=400,
                message="Invalid email",
                additional_response={"error": "Please provide a valid email address"},
            )

        if not re.fullmatch(r"[6-9]\d{9}", user_data.get("phonecontact")):
            return custom_response(
                status_code=400,
                message="Invalid phone number",
                additional_response={
                    "error": "Please provide a valid 10-digit Indian mobile number"
                },
            )

        password = user_data.get("password")

        if len(password) < 8:
            return custom_response(
                status_code=400,
                message="Password length is smaller then 8",
                additional_response={
                    "error": "Password must be at least 8 characters long"
                },
            )

        if not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password):
            return custom_response(
                status_code=400,
                message="Invalid password",
                additional_response={
                    "error": "Password must contain at least one letter and one number"
                },
            )

        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        base_query = """
            INSERT INTO users
            (username, role, email, phonecontact, password,money_left)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING userid
        """

        params = (
            user_data.get("username"),
            user_data.get("role"),
            user_data.get("email"),
            user_data.get("phonecontact"),
            hashed_password,
            2000
        )

        result = await db.modify(base_query, params)

        if not result:
            return custom_response(
                status_code=500,
                message="Internal server error in creating user",
                additional_response={"error": "Try after sometime"},
            )

        user_id = result[0][0]

        access_token = create_access_token({
            "sub": str(user_id),
            "role": user_data["role"]
        })

        response = custom_response(
            status_code=201,
            message="User created successfully",
            additional_response={
                "user": {
                    "userid": user_id,
                    "username": user_data["username"],
                    "email": user_data["email"],
                    "role": user_data["role"]
                }
            }
        )

        response.set_cookie(
            key="access_token",
            value=access_token,
            httponly=True,
            secure=False,
            samesite="lax",
            max_age=1800,
            path="/"
        )

        return response

    except psycopg.errors.UniqueViolation:
        traceback.print_exc()
        return custom_response(
            status_code=409,
            message="User already exists",
            additional_response={
                "error": "Email or phone number is already registered"
            },
        )

    except Exception as e:
        print("Error in the create user service:", str(e))
        traceback.print_exc()
        return custom_response(
            status_code=500,
            message="Internal server error",
            additional_response={"error": "Something went wrong"},
        )

async def signin_service(user_data):
    try:
        email = user_data.get("email", "").strip().lower()
        password = user_data.get("password", "")

        if not email or not password:
            return custom_response(
                status_code=400,
                message="Email and password are required",
                additional_response={}
            )

        query = """
            SELECT userid, username, email, role, password
            FROM users
            WHERE email = %s
        """

        user = await db.get_many(query, (email,))
        print("user:", user)

        if not user:
            return custom_response(
                status_code=401,
                message="Invalid email or password",
                additional_response={}
            )

        password_valid = bcrypt.checkpw(
            password.encode("utf-8"),
            user[0][4].encode("utf-8")
        )

        if not password_valid:
            return custom_response(
                status_code=401,
                message="Invalid email or password",
                additional_response={}
            )

        access_token = create_access_token({
            "sub": str(user[0][0]),
            "role": user[0][3]
        })

        result = custom_response(
            status_code=200,
            message="Login successful",
            additional_response={
                "user": {
                    "userid": user[0][0],
                    "username": user[0][1],
                    "email": user[0][2],
                    "role": user[0][3]
                }
            }
        )

        # Set HttpOnly cookie
        result.set_cookie(
            key="access_token",
            value=access_token,
            httponly=True,
            secure=False,
            samesite="lax",
            max_age=1800,
            path="/"
        )

        return result

    except Exception as e:
        print("Signin error:", str(e))
        traceback.print_exc()

        return custom_response(
            status_code=500,
            message="Internal server error",
            additional_response={}
        )

async def logout_service():
    response = JSONResponse(
        status_code=200,
        content={"message": "Logout successful"}
    )

    response.delete_cookie(
        key="access_token",
        httponly=True,
        secure=False,  # True in production with HTTPS
        samesite="lax",
        path="/"
    )
    return response

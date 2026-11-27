
from datetime import date, datetime, time
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field

from db import authenticate_user, test_connection, get_connection

app = FastAPI(title="CMED Tutoring Hub API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TutoringRequestCreate(BaseModel):
    student_email: EmailStr
    tutor_id: int
    subject_name: str = Field(min_length=1, max_length=100)
    availability_id: int
    request_details: Optional[str] = Field(default=None, max_length=500)


class AvailabilityCreate(BaseModel):
    tutor_id: int
    tutor_email: EmailStr
    session_date: date
    start_time: time
    end_time: time
    location_type: str
    location_details: Optional[str] = Field(default=None, max_length=200)
    meeting_platform: Optional[str] = Field(default=None, max_length=50)
    meeting_link: Optional[str] = Field(default=None, max_length=500)


class SessionDecision(BaseModel):
    tutor_id: int
    tutor_email: EmailStr
    decision: str


class SessionComplete(BaseModel):
    tutor_id: int
    tutor_email: EmailStr


class StudentFeedbackCreate(BaseModel):
    student_email: EmailStr
    session_id: int
    rating: int = Field(ge=1, le=5)
    comments: Optional[str] = Field(default=None, max_length=1000)


class TutorFeedbackCreate(BaseModel):
    tutor_id: int
    tutor_email: EmailStr
    session_id: int
    participation: int = Field(ge=1, le=5)
    preparation: int = Field(ge=1, le=5)
    engagement: int = Field(ge=1, le=5)
    comments: Optional[str] = Field(default=None, max_length=1000)


@app.get("/")
def home():
    return {"message": "CMED API is running"}


@app.get("/api/db-test")
def database_test():
    try:
        database, version = test_connection()
        return {
            "status": "success",
            "database": database,
            "version": version
        }
    except Exception as error:
        print("Database error:", repr(error))
        raise HTTPException(
            status_code=500,
            detail="Database connection failed"
        )


@app.post("/api/login")
def login(request: LoginRequest):
    try:
        user = authenticate_user(
            request.email,
            request.password
        )

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Invalid email, password, or account status"
            )

        return {
            "success": True,
            "user": user
        }

    except HTTPException:
        raise
    except Exception as error:
        print("Login error:", repr(error))
        raise HTTPException(
            status_code=500,
            detail="Unable to complete login"
        )

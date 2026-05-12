from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, Field, field_validator
from pydantic import EmailStr, conint, constr
from typing import Optional
import re

app = FastAPI()

class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    age: conint(gt=18, lt=120)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = 'Unknown'

    @field_validator('username')
    @classmethod
    def username_alphanumeric(cls, v):
        if not re.match(r'^[a-zA-Z0-9_]+$', v):
            raise ValueError('Username must contain only letters, numbers and underscore')
        return v

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = []
    for error in exc.errors():
        field = ".".join(error.get("loc", []))
        msg = error.get("msg", "")
        errors.append({field: msg})
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": "Validation failed", "errors": errors}
    )

@app.post("/register")
async def register_user(user: User):
    return {"message": f"User {user.username} registered successfully", "user": user.model_dump()}
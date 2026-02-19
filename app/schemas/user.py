from typing import Optional, Any, Annotated
from pydantic import BaseModel, EmailStr, Field, root_validator

class APIResponse(BaseModel):
    success: bool
    message: str
    data: Any = None

class UserSignupRequest(BaseModel):
    email: Optional[EmailStr] = None
    phone: Optional[Annotated[str, Field(pattern=r"^\+?[1-9]\d{1,14}$")]] = None  # E.164 format
    password: str 
    referral_code: Optional[str] = None

    @root_validator(pre=True)
    def validate_fields(cls, values):
        # Ensure either email or phone is provided
        if not values.get("email") and not values.get("phone"):
            raise ValueError("Either email or phone number must be provided")

        # Validate password rules
        password = values.get("password")
        if password:
            if len(password) < 8:
                raise ValueError("Password must be at least 8 characters long")
            if not any(char.isupper() for char in password):
                raise ValueError("Password must contain at least one uppercase letter")
            if not any(char.islower() for char in password):
                raise ValueError("Password must contain at least one lowercase letter")
            if not any(char.isdigit() for char in password):
                raise ValueError("Password must contain at least one digit")
            if not any(char in "@$!%*?&" for char in password):
                raise ValueError("Password must contain at least one special character (@$!%*?&)")

        return values

class UserSignupResponse(APIResponse):
    pass

class OTPVerificationRequest(BaseModel):
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    otp: str

    @classmethod
    def validate(cls, values):
        if not values.get("email") and not values.get("phone"):
            raise ValueError("Either email or phone number must be provided")
        return values

class OTPVerificationResponse(APIResponse):
    pass
import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.entities import User
from app.schemas.user import UserSignupRequest, OTPVerificationRequest
from app.core.config import settings
from passlib.context import CryptContext
from datetime import datetime, timedelta

# Mock OTP storage
otp_storage = {}

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    # Truncate the password to 72 bytes to comply with bcrypt limitations
    truncated_password = password.encode("utf-8")[:72].decode("utf-8", errors="ignore")
    return pwd_context.hash(truncated_password)

# Function to send OTP via email
def send_otp_email(recipient_email: str, otp: str):
    sender_email = settings.SMTP_EMAIL  # Use email from .env
    sender_password = settings.SMTP_PASSWORD  # Use password from .env

    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = "Your OTP for Chuks Kitchen"

    body = f"Your OTP is: {otp}"
    message.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP_SSL(settings.SMTP_SERVER, settings.SMTP_PORT) as server:  # Use SMTP_SSL for port 465
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, message.as_string())
    except Exception as e:
        print(f"Failed to send email: {e}")

# Signup logic
def signup_logic(user: UserSignupRequest, db: Session):
    existing_user = db.query(User).filter((User.email == user.email) | (User.phone == user.phone)).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email or phone number already registered")
    if user.referral_code and user.referral_code != "VALID_CODE":  # Replace with actual referral validation logic
        raise HTTPException(status_code=400, detail="Invalid or expired referral code")
    otp = str(random.randint(100000, 999999))  # Generate a 6-digit OTP
    expiry = datetime.now() + timedelta(minutes=5)  # Set OTP expiry time (e.g., 5 minutes from now)
    otp_storage[(user.email or user.phone).lower()] = {'otp': int(otp), 'expiry': expiry, 'user_data': user}  # Store OTP, expiry time, and user data
    if user.email:
        send_otp_email(user.email, otp)  # Send OTP via email

    return "OTP sent to your email or phone"

# OTP verification logic
def verify_otp_logic(data: OTPVerificationRequest, db: Session):
    identifier = (data.email or data.phone).lower()  # Normalize identifier to lowercase
    # Check if OTP is expired
    if identifier not in otp_storage or otp_storage[identifier]['otp'] != int(data.otp):
        print("Invalid or expired OTP")  # Debug log
        raise HTTPException(status_code=400, detail="Invalid or expired OTP")
    if otp_storage[identifier]['expiry'] < datetime.now():
        print("OTP has expired")  # Debug log
        del otp_storage[identifier]  # Remove expired OTP
        raise HTTPException(status_code=400, detail="OTP has expired")

    # Check if email or phone number already exists in the database
    existing_user = db.query(User).filter((User.email == data.email) | (User.phone == data.phone)).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email or phone number already registered")

    # Save the user to the database after successful OTP verification
    user_data = otp_storage[identifier]['user_data']
    new_user = User(
        email=user_data.email,
        phone=user_data.phone,
        password=hash_password(user_data.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Remove OTP after successful verification
    del otp_storage[identifier]
    print("OTP verified successfully")  # Debug log
    return "OTP verified successfully"
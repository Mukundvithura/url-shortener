from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models import User
from schemas import UserCreate, UserResponse, UserLogin, TokenResponse
from core.security import (
    hash_password,
    verify_password,
    create_access_token,
)

router = APIRouter(prefix="/auth", tags=["Authentication"])
@router.post("/register", response_model=UserResponse)
def register(user: UserCreate):

    db: Session = SessionLocal()

    try:

        existing_user = (
            db.query(User)
            .filter(User.email == user.email)
            .first()
        )

        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="Email already registered"
            )

        # Hash password
        password_hash = hash_password(user.password)
        # Create user
        new_user = User(
            username=user.username,
            email=user.email,
            password_hash=password_hash
        )

        # Save to database
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

    finally:
        db.close()

@router.post("/login", response_model=TokenResponse)
def login(user: UserLogin):
    db: Session = SessionLocal()

    try:
        db_user = (
            db.query(User)
            .filter(User.email == user.email)
            .first()
        )

        if not db_user:
            raise HTTPException(
                status_code=401,
                detail="Invalid Credentials"
            )

        is_password_valid = verify_password(
            user.password,
            db_user.password_hash
)
        

        if not is_password_valid:
            raise HTTPException(
                status_code=401,
                detail="Invalid Credentials"
            )
        token = create_access_token(db_user.id)
        return {
            "access_token": token,
            "token_type": "bearer"
        }
    finally:
        db.close()
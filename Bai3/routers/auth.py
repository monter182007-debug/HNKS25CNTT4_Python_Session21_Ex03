from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
import models
import schemas
import security

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post('/register',response_model=schemas.UserResponse,status_code=status.HTTP_201_CREATED)
def register_user(user_data: schemas.RegisterRequest, db: Session = Depends(get_db)):
    user_in_db = db.query(models.User).filter(models.User.email == user_data.email).first()

    if user_in_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email này đã được đăng ký trong hệ thống."
        )

    hashed_pwd = security.hash_password(user_data.password)

    new_user = models.User(
        email=user_data.email,
        password_hash=hashed_pwd,
        full_name=user_data.full_name,
        role="student",       
        is_active=True
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return  new_user

@router.post("/login")
def login_user(user_data: schemas.LoginRequest, db: Session = Depends(get_db)):
    user_in_db = db.query(models.User).filter(models.User.email == user_data.email).first()

    if not user_in_db or not security.verify_password(user_data.password, user_in_db.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email hoặc mật khẩu không chính xác."
        )

    access_token = security.generate_user_token(
        user_id=user_in_db.id,
        email=user_in_db.email,
        role=user_in_db.role
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": 1800, 
        "message": "Đăng nhập thành công"
    }
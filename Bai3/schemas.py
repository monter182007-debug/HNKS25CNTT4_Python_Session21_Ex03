from pydantic import BaseModel, EmailStr, validator
import re  # Ham tim kiem nhanh hon

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    full_name: str

    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Mật khẩu phải có tối thiểu 8 ký tự.')
        if not re.search(r'[A-Z]', v):
            raise ValueError('Mật khẩu phải có ít nhất một chữ hoa.')
        if not re.search(r'[a-z]', v):
            raise ValueError('Mật khẩu phải có ít nhất một chữ thường.')
        if not re.search(r'[0-9]', v):
            raise ValueError('Mật khẩu phải có ít nhất một chữ số.')
        return v

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    role: str
    is_active: bool


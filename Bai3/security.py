import bcrypt
import jwt
import time

SECRET_KEY = "super-secret-key-of-emart-platform"

ALGORITHM = "HS256"

def hash_password(password: str, cost_factor: int = 12) -> str:
    password_bytes = password.encode('utf-8')

    salt = bcrypt.gensalt(rounds=cost_factor)

    hashed_bytes = bcrypt.hashpw(password_bytes, salt)

    return hashed_bytes.decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:

    password_bytes = plain_password.encode('utf-8')
    hashed_bytes = hashed_password.encode('utf-8')

    return bcrypt.checkpw(password_bytes, hashed_bytes)

def generate_user_token(user_id: int, email: str, role: str = "student") -> str:

    payload = {
        "user_id": user_id,
        "email": email,
        "role": role,
        "exp": int(time.time()) + 1800  # Token có hạn trong (30 phút)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token
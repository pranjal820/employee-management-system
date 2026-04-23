from jose import JWTError,jwt
from passlib.context import CryptContext
from datetime import datetime,timedelta
from app.core.config import settings


pwd_context = CryptContext(schemes=['bcrypt'])

def hash_password(plain_password: str) -> str:
    return pwd_context.hash(plain_password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict) -> str:
    
    payload = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )
    payload.update({
        "exp": expire,           # jwt library reads this to check expiry
        "type": "access"         # so we can distinguish access vs refresh tokens
    })

    # jwt.encode signs the payload with SECRET_KEY using ALGORITHM (HS256).
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

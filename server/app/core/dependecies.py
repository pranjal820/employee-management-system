from app.db.database import SessionLocal
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.security import decode_token

def get_db():
  db = SessionLocal()
  try:
    yield db        # hand session to the route — pause here
  finally:
    db.close()  # ALWAYS runs — prevents connection leaks

security = HTTPBearer()


def get_current_user(credentails : HTTPAuthorizationCredentials = Depends(security)):
  token : credentails.credentials

  payload = decode_token(token)

  if payload  is None:
    raise 

  user_id = payload.sub()
  if user_id is None:
    raise

  return 


  

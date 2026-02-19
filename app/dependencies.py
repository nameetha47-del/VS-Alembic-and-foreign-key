from sqlalchemy.orm import Session
from fastapi import Depends
  # adjust according to your project
from .database import SessionLocal
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user():
    # placeholder function
    return {"user": "test"}

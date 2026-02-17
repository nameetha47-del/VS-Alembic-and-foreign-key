from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import schemas, crud

router = APIRouter(prefix="/banks", tags=["Banks"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_bank(bank: schemas.BankCreate, db: Session = Depends(get_db)):
    return crud.create_bank(db, bank)

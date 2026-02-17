from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import schemas, crud, models

router = APIRouter(prefix="/accounts", tags=["Accounts"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# POST endpoint to create an account
@router.post("/")
def create_account(account: schemas.AccountCreate, db: Session = Depends(get_db)):
    return crud.create_account(db, account)

# GET endpoint to fetch all accounts with their bank details
@router.get("/")
def get_accounts_with_bank(db: Session = Depends(get_db)):
    accounts = db.query(models.Account).join(models.Bank).all()
    result = []
    for account in accounts:
        result.append({
            "id": account.id,
            "account_number": account.account_number,
            "holder_name": account.holder_name,
            "balance": account.balance,
            "bank": {
                "id": account.bank.id,
                "name": account.bank.name,
                "branch": account.bank.branch,
                "ifsc": account.bank.ifsc
            }
        })
    return result

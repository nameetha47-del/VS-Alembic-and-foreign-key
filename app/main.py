from fastapi import FastAPI
from app.routers import bank, account

app = FastAPI(title="Bank Account System")

app.include_router(bank.router)
app.include_router(account.router)

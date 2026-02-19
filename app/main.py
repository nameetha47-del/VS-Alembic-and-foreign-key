from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, auth

app = FastAPI(title="FastAPI JWT + Alembic")


class UserRequest(BaseModel):
    email: str
    password: str


@app.post("/register")
def register(user: UserRequest, db: Session = Depends(get_db)):

    if models.get_user(db, user.email):
        raise HTTPException(status_code=400, detail="Email exists")

    models.create_user(db, user.email, user.password)

    return {"message": "Registered successfully"}


@app.post("/login")
def login(user: UserRequest, db: Session = Depends(get_db)):

    db_user = models.get_user(db, user.email)

    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    if not models.pwd_context.verify(
        user.password,
        db_user.hashed_password
    ):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = auth.create_access_token({"sub": db_user.email})

    return {
        "access_token": token,
        "token_type": "bearer"
    }


@app.get("/protected")
def protected(
    current_user: models.User = Depends(auth.get_current_user)
):
    return {"message": f"Hello {current_user.email}"}

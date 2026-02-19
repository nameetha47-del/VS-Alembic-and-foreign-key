from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from app.database import Base

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


from sqlalchemy import Column, Integer, String, Boolean   # Boolean add pannunga

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    disabled = Column(Boolean, default=False)  


def create_user(db: Session, email: str, password: str):
    hashed = pwd_context.hash(password)
    user = User(email=email, hashed_password=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

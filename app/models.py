<<<<<<< HEAD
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
=======
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Bank(Base):
    __tablename__ = "banks"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    branch = Column(String, nullable=False)
    ifsc = Column(String, unique=True, nullable=False)

    accounts = relationship("Account", back_populates="bank")


class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    account_number = Column(String, unique=True, nullable=False)
    holder_name = Column(String, nullable=False)
    balance = Column(Float, default=0.0)

    bank_id = Column(Integer, ForeignKey("banks.id"))
    bank = relationship("Bank", back_populates="accounts")
>>>>>>> 05ec1abe8fddd9e08e7f7be251bffabeea46bbfb

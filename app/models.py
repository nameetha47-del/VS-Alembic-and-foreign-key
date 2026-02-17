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

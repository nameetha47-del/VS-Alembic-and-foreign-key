from pydantic import BaseModel

class BankCreate(BaseModel):
    name: str
    branch: str
    ifsc: str


class AccountCreate(BaseModel):
    account_number: str
    holder_name: str
    balance: float
    bank_id: int

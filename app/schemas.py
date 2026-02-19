<<<<<<< HEAD
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
=======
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
>>>>>>> 05ec1abe8fddd9e08e7f7be251bffabeea46bbfb

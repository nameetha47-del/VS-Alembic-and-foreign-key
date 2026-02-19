import os
from dotenv import load_dotenv
from datetime import timedelta

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:0214@localhost:5432/jwt_DB")
SECRET_KEY = os.getenv("SECRET_KEY", "mysecretjwtkey123")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

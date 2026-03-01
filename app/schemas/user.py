from pydantic import BaseModel, EmailStr
from datetime import datetime


class User(BaseModel):
    id : int
    email : EmailStr
    fist_name : str
    second_name : str
    hashed_password : str
    is_active : bool
    created_at : datetime

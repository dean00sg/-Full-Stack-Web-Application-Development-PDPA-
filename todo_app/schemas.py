from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    username: str
    password: str

class TodoCreate(BaseModel):
    task: str
    status: str = "Pending"
    due: date

class TodoResponse(BaseModel):
    id: int
    task: str
    status: str
    due: date

    class Config:
        from_attributes = True

from pydantic import BaseModel, EmailStr
from datetime import datetime


class PostCreate (BaseModel):
    title: str
    content: str
    
class Usercreate (BaseModel):
    email: EmailStr
    id: int
    created_at: datetime
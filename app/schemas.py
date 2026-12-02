from pydantic import BaseModel, EmailStr


class PostCreate (BaseModel):
    title: str
    content: str
    
class Usercreate (BaseModel):
    email: EmailStr
    password: str
    
class UserOut (BaseModel):
    id: int
    email: EmailStr
    
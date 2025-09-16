
from typing import Optional
from typing_extensions import Annotated
from pydantic import BaseModel, EmailStr, Field
from datetime  import datetime
from pydantic.types import conint


class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: str
    created_at: datetime

    model_config = {
        "from_attributes" : True
    }

class UserLogin(BaseModel):
    email: EmailStr
    password: str

    model_config = {
        "from_attributes": True
    }

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None


class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass

class Post(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner : UserOut
    model_config = {
        "from_attributes": True
    }

class PostOut(BaseModel):
    Post: Post
    votes: int

    model_config = {
        "from_attributes": True
    }
    
class Vote(BaseModel):
    post_id: int
    dir: Annotated[int, Field(ge=0, le=1)] #1 for like, 0 for dislike
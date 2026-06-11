from datetime import datetime
from pydantic import BaseModel, ConfigDict, HttpUrl

class URLCreate(BaseModel):
    original_url: HttpUrl


class URLResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    short_code: str
    original_url: HttpUrl
    click_count: int
    created_at: datetime
    user_id: int
    id: int

class UserCreate(BaseModel):
    username:str
    email:str
    password:str

class UserResponse(BaseModel):
    username:str
    email:str
    id:int

class UserLogin(BaseModel):
    email:str
    password:str

class TokenResponse(BaseModel):
    access_token:str
    token_type:str




from datetime import datetime
from uuid import UUID
from pydantic import (
    BaseModel,
    Field,
    field_validator,
    EmailStr,
    ConfigDict
)
class UserCreate(BaseModel):
    firstname:str=Field(min_length=2,max_length=100)
    email:EmailStr=Field(max_length=255)
    password:str=Field(min_length=8,max_length=128)
    model_config=ConfigDict(extra="forbid")
    @field_validator("firstname",mode="before")
    @classmethod
    def validate_firstname(cls,value):
        if isinstance(value,str):
            return value.strip()
        return value
    @field_validator("email")
    @classmethod
    def normalize_email(str,value):
        return value.lower()

class UserLogin(BaseModel):
    email:EmailStr=Field(max_length=255)
    password:str=Field(min_length=8,max_length=255)
    model_config=ConfigDict(extra="forbid")
    @field_validator("email")
    @classmethod
    def normalize_email(str,value):
        return value.lower()

class UserResponse(BaseModel):
    id:UUID
    firstname:str
    email:EmailStr
    is_active:bool
    is_verified:bool
    created_at:datetime
    updated_at:datetime
    model_config = ConfigDict(from_attributes=True)
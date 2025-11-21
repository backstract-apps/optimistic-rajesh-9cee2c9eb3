from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Notes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None


class ReadNotes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetNotesIdQueryParams(BaseModel):
    """Query parameter validation for get_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

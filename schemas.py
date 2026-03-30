from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    udyam_registration: Optional[str]=None
    is_msme: Optional[Union[int, float]]=None


class ReadCompanies(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    udyam_registration: Optional[str]=None
    is_msme: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Tenders(BaseModel):
    title: Optional[str]=None
    branch: Optional[str]=None
    estimated_value: Optional[float]=None
    mii_category: Optional[str]=None
    closing_dt: Optional[Any]=None


class ReadTenders(BaseModel):
    title: Optional[str]=None
    branch: Optional[str]=None
    estimated_value: Optional[float]=None
    mii_category: Optional[str]=None
    closing_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Bids(BaseModel):
    tender_id: Optional[Union[int, float]]=None
    company_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    submitted_at_dt: Optional[Any]=None


class ReadBids(BaseModel):
    tender_id: Optional[Union[int, float]]=None
    company_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    submitted_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Documents(BaseModel):
    company_id: Optional[Union[int, float]]=None
    doc_type: Optional[str]=None
    file_path: Optional[str]=None
    expiry_dt: Optional[Any]=None


class ReadDocuments(BaseModel):
    company_id: Optional[Union[int, float]]=None
    doc_type: Optional[str]=None
    file_path: Optional[str]=None
    expiry_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTenders(BaseModel):
    title: Optional[str]=None
    branch: Optional[str]=None
    estimated_value: Optional[Any]=None
    mii_category: Optional[str]=None
    closing_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTendersId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    branch: Optional[str]=None
    estimated_value: Optional[Any]=None
    mii_category: Optional[str]=None
    closing_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDocuments(BaseModel):
    company_id: Optional[Union[int, float]]=None
    doc_type: Optional[str]=None
    file_path: Optional[str]=None
    expiry_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDocumentsId(BaseModel):
    id: Union[int, float] = Field(...)
    company_id: Optional[Union[int, float]]=None
    doc_type: Optional[str]=None
    file_path: Optional[str]=None
    expiry_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBids(BaseModel):
    tender_id: Optional[Union[int, float]]=None
    company_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBidsId(BaseModel):
    id: Union[int, float] = Field(...)
    tender_id: Optional[Union[int, float]]=None
    company_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    udyam_registration: Optional[str]=None
    is_msme: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutCompaniesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    udyam_registration: Optional[str]=None
    is_msme: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCompaniesIdQueryParams(BaseModel):
    """Query parameter validation for get_companies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTendersIdQueryParams(BaseModel):
    """Query parameter validation for get_tenders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for get_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBidsIdQueryParams(BaseModel):
    """Query parameter validation for get_bids_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCompaniesIdQueryParams(BaseModel):
    """Query parameter validation for delete_companies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTendersIdQueryParams(BaseModel):
    """Query parameter validation for delete_tenders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBidsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bids_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

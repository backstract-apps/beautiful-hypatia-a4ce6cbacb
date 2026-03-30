from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_companies(request: Request, db: Session):

    query = db.query(models.Companies)

    companies_all = query.all()
    companies_all = (
        [new_data.to_dict() for new_data in companies_all]
        if companies_all
        else companies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_all": companies_all},
    }
    return res


async def get_companies_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.id == id))

    companies_one = query.first()

    companies_one = (
        (
            companies_one.to_dict()
            if hasattr(companies_one, "to_dict")
            else vars(companies_one)
        )
        if companies_one
        else companies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_one": companies_one},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_tenders(request: Request, db: Session):

    query = db.query(models.Tenders)

    tenders_all = query.all()
    tenders_all = (
        [new_data.to_dict() for new_data in tenders_all] if tenders_all else tenders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_all": tenders_all},
    }
    return res


async def get_tenders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))

    tenders_one = query.first()

    tenders_one = (
        (
            tenders_one.to_dict()
            if hasattr(tenders_one, "to_dict")
            else vars(tenders_one)
        )
        if tenders_one
        else tenders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_one": tenders_one},
    }
    return res


async def post_tenders(
    request: Request,
    db: Session,
    raw_data: schemas.PostTenders,
):
    title: str = raw_data.title
    branch: str = raw_data.branch
    estimated_value: float = raw_data.estimated_value
    mii_category: str = raw_data.mii_category
    closing_dt: str = convert_to_datetime(raw_data.closing_dt)

    record_to_be_added = {
        "title": title,
        "branch": branch,
        "closing_dt": closing_dt,
        "mii_category": mii_category,
        "estimated_value": estimated_value,
    }
    new_tenders = models.Tenders(**record_to_be_added)
    db.add(new_tenders)
    db.commit()
    # db.refresh(new_tenders)
    tenders_inserted_record = new_tenders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_inserted_record": tenders_inserted_record},
    }
    return res


async def put_tenders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTendersId,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    branch: str = raw_data.branch
    estimated_value: float = raw_data.estimated_value
    mii_category: str = raw_data.mii_category
    closing_dt: str = convert_to_datetime(raw_data.closing_dt)

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))
    tenders_edited_record = query.first()

    if tenders_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "branch": branch,
            "closing_dt": closing_dt,
            "mii_category": mii_category,
            "estimated_value": estimated_value,
        }.items():
            setattr(tenders_edited_record, key, value)

        db.commit()

        # db.refresh(tenders_edited_record)

        tenders_edited_record = (
            tenders_edited_record.to_dict()
            if hasattr(tenders_edited_record, "to_dict")
            else vars(tenders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_edited_record": tenders_edited_record},
    }
    return res


async def get_documents(request: Request, db: Session):

    query = db.query(models.Documents)

    documents_all = query.all()
    documents_all = (
        [new_data.to_dict() for new_data in documents_all]
        if documents_all
        else documents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_all": documents_all},
    }
    return res


async def get_documents_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    documents_one = query.first()

    documents_one = (
        (
            documents_one.to_dict()
            if hasattr(documents_one, "to_dict")
            else vars(documents_one)
        )
        if documents_one
        else documents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_one": documents_one},
    }
    return res


async def post_documents(
    request: Request,
    db: Session,
    raw_data: schemas.PostDocuments,
):
    company_id: Union[int, float] = raw_data.company_id
    doc_type: str = raw_data.doc_type
    file_path: str = raw_data.file_path
    expiry_dt: str = convert_to_datetime(raw_data.expiry_dt)

    record_to_be_added = {
        "doc_type": doc_type,
        "expiry_dt": expiry_dt,
        "file_path": file_path,
        "company_id": company_id,
    }
    new_documents = models.Documents(**record_to_be_added)
    db.add(new_documents)
    db.commit()
    # db.refresh(new_documents)
    documents_inserted_record = new_documents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_inserted_record": documents_inserted_record},
    }
    return res


async def put_documents_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDocumentsId,
):
    id: Union[int, float] = raw_data.id
    company_id: Union[int, float] = raw_data.company_id
    doc_type: str = raw_data.doc_type
    file_path: str = raw_data.file_path
    expiry_dt: str = convert_to_datetime(raw_data.expiry_dt)

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))
    documents_edited_record = query.first()

    if documents_edited_record:
        for key, value in {
            "id": id,
            "doc_type": doc_type,
            "expiry_dt": expiry_dt,
            "file_path": file_path,
            "company_id": company_id,
        }.items():
            setattr(documents_edited_record, key, value)

        db.commit()

        # db.refresh(documents_edited_record)

        documents_edited_record = (
            documents_edited_record.to_dict()
            if hasattr(documents_edited_record, "to_dict")
            else vars(documents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_edited_record": documents_edited_record},
    }
    return res


async def get_bids(request: Request, db: Session):

    query = db.query(models.Bids)

    bids_all = query.all()
    bids_all = [new_data.to_dict() for new_data in bids_all] if bids_all else bids_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bids_all": bids_all},
    }
    return res


async def get_bids_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bids)
    query = query.filter(and_(models.Bids.id == id))

    bids_one = query.first()

    bids_one = (
        (bids_one.to_dict() if hasattr(bids_one, "to_dict") else vars(bids_one))
        if bids_one
        else bids_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bids_one": bids_one},
    }
    return res


async def post_bids(
    request: Request,
    db: Session,
    raw_data: schemas.PostBids,
):
    tender_id: Union[int, float] = raw_data.tender_id
    company_id: Union[int, float] = raw_data.company_id
    status: str = raw_data.status
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)

    record_to_be_added = {
        "status": status,
        "tender_id": tender_id,
        "company_id": company_id,
        "submitted_at_dt": submitted_at_dt,
    }
    new_bids = models.Bids(**record_to_be_added)
    db.add(new_bids)
    db.commit()
    # db.refresh(new_bids)
    bids_inserted_record = new_bids.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bids_inserted_record": bids_inserted_record},
    }
    return res


async def put_bids_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBidsId,
):
    id: Union[int, float] = raw_data.id
    tender_id: Union[int, float] = raw_data.tender_id
    company_id: Union[int, float] = raw_data.company_id
    status: str = raw_data.status
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)

    query = db.query(models.Bids)
    query = query.filter(and_(models.Bids.id == id))
    bids_edited_record = query.first()

    if bids_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "tender_id": tender_id,
            "company_id": company_id,
            "submitted_at_dt": submitted_at_dt,
        }.items():
            setattr(bids_edited_record, key, value)

        db.commit()

        # db.refresh(bids_edited_record)

        bids_edited_record = (
            bids_edited_record.to_dict()
            if hasattr(bids_edited_record, "to_dict")
            else vars(bids_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bids_edited_record": bids_edited_record},
    }
    return res


async def post_companies(
    request: Request,
    db: Session,
    raw_data: schemas.PostCompanies,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    udyam_registration: str = raw_data.udyam_registration
    is_msme: Union[int, float] = raw_data.is_msme

    record_to_be_added = {
        "name": name,
        "is_msme": is_msme,
        "user_id": user_id,
        "udyam_registration": udyam_registration,
    }
    new_companies = models.Companies(**record_to_be_added)
    db.add(new_companies)
    db.commit()
    # db.refresh(new_companies)
    companies_inserted_record = new_companies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_inserted_record": companies_inserted_record},
    }
    return res


async def put_companies_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCompaniesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    udyam_registration: str = raw_data.udyam_registration
    is_msme: Union[int, float] = raw_data.is_msme

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.id == id))
    companies_edited_record = query.first()

    if companies_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "is_msme": is_msme,
            "user_id": user_id,
            "udyam_registration": udyam_registration,
        }.items():
            setattr(companies_edited_record, key, value)

        db.commit()

        # db.refresh(companies_edited_record)

        companies_edited_record = (
            companies_edited_record.to_dict()
            if hasattr(companies_edited_record, "to_dict")
            else vars(companies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_edited_record": companies_edited_record},
    }
    return res


async def delete_companies_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        companies_deleted = record_to_delete.to_dict()
    else:
        companies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_deleted": companies_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def delete_documents_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        documents_deleted = record_to_delete.to_dict()
    else:
        documents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_deleted": documents_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """Wa1eBo2u1UDJRzaNcZfRp-bYI2gfgu6kBNFr2u_wxWU="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def delete_tenders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tenders_deleted = record_to_delete.to_dict()
    else:
        tenders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_deleted": tenders_deleted},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJzYXVteWEuc2luZ2hAbm92b3N0YWNrLmNvbSIsICJ1c2VyX2lkIjogIjI4Mjk4MDE5MzE5NzRjMmVhMjcxYjFjYzIxNWEyYjY0IiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMDEiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogIjI4Mjk4MDE5MzE5NzRjMmVhMjcxYjFjYzIxNWEyYjY0IiwgInNpZ251cF9xdWVzdGlvbiI6IDAsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc1NDU2MTk5LCAiZXhwaXJ5X3RpbWUiOiAxNzc1NDU2MTk5fduQzFK4X5dqo96Cs9lMSx9V5UOy-C5wbjkv92behOwYwQRtU5UspI32Pukxl8_qvjzoeIPOuDfism6TeWmzdgw",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "http://local.backstract.io/sigma/api/v1/sso/auth/google/login?collection_id=coll_39d60466a0c8473d981933e97d979467",
                    headers=headers,
                )

            res.raise_for_status()
            print(res.json())

        google_login()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def delete_bids_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bids)
    query = query.filter(and_(models.Bids.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bids_deleted = record_to_delete.to_dict()
    else:
        bids_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bids_deleted": bids_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    # define client

    try:
        print(f"callback: {request}")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res

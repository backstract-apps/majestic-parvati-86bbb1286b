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
    db.refresh(new_users)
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

        db.refresh(users_edited_record)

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


async def get_orders(request: Request, db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def get_orders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res


async def post_orders(
    request: Request,
    db: Session,
    raw_data: schemas.PostOrders,
):
    listing_id: Union[int, float] = raw_data.listing_id
    buyer_user_id: Union[int, float] = raw_data.buyer_user_id
    quantity_ordered: Union[int, float] = raw_data.quantity_ordered
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "listing_id": listing_id,
        "buyer_user_id": buyer_user_id,
        "created_at_dt": created_at_dt,
        "quantity_ordered": quantity_ordered,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def put_orders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOrdersId,
):
    id: Union[int, float] = raw_data.id
    listing_id: Union[int, float] = raw_data.listing_id
    buyer_user_id: Union[int, float] = raw_data.buyer_user_id
    quantity_ordered: Union[int, float] = raw_data.quantity_ordered
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "listing_id": listing_id,
            "buyer_user_id": buyer_user_id,
            "created_at_dt": created_at_dt,
            "quantity_ordered": quantity_ordered,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()

        db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def delete_orders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
    }
    return res


async def get_farmer_profiles(request: Request, db: Session):

    query = db.query(models.FarmerProfiles)

    farmer_profiles_all = query.all()
    farmer_profiles_all = (
        [new_data.to_dict() for new_data in farmer_profiles_all]
        if farmer_profiles_all
        else farmer_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"farmer_profiles_all": farmer_profiles_all},
    }
    return res


async def get_farmer_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.FarmerProfiles)
    query = query.filter(and_(models.FarmerProfiles.id == id))

    farmer_profiles_one = query.first()

    farmer_profiles_one = (
        (
            farmer_profiles_one.to_dict()
            if hasattr(farmer_profiles_one, "to_dict")
            else vars(farmer_profiles_one)
        )
        if farmer_profiles_one
        else farmer_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"farmer_profiles_one": farmer_profiles_one},
    }
    return res


async def post_farmer_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostFarmerProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    farm_name: str = raw_data.farm_name
    is_verified: Union[int, float] = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "farm_name": farm_name,
        "is_verified": is_verified,
        "created_at_dt": created_at_dt,
    }
    new_farmer_profiles = models.FarmerProfiles(**record_to_be_added)
    db.add(new_farmer_profiles)
    db.commit()
    db.refresh(new_farmer_profiles)
    farmer_profiles_inserted_record = new_farmer_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"farmer_profiles_inserted_record": farmer_profiles_inserted_record},
    }
    return res


async def put_farmer_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFarmerProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    farm_name: str = raw_data.farm_name
    is_verified: Union[int, float] = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.FarmerProfiles)
    query = query.filter(and_(models.FarmerProfiles.id == id))
    farmer_profiles_edited_record = query.first()

    if farmer_profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "farm_name": farm_name,
            "is_verified": is_verified,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(farmer_profiles_edited_record, key, value)

        db.commit()

        db.refresh(farmer_profiles_edited_record)

        farmer_profiles_edited_record = (
            farmer_profiles_edited_record.to_dict()
            if hasattr(farmer_profiles_edited_record, "to_dict")
            else vars(farmer_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"farmer_profiles_edited_record": farmer_profiles_edited_record},
    }
    return res


async def delete_farmer_profiles_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.FarmerProfiles)
    query = query.filter(and_(models.FarmerProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        farmer_profiles_deleted = record_to_delete.to_dict()
    else:
        farmer_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"farmer_profiles_deleted": farmer_profiles_deleted},
    }
    return res


async def get_product_listings(request: Request, db: Session):

    query = db.query(models.ProductListings)

    product_listings_all = query.all()
    product_listings_all = (
        [new_data.to_dict() for new_data in product_listings_all]
        if product_listings_all
        else product_listings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_listings_all": product_listings_all},
    }
    return res


async def get_product_listings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ProductListings)
    query = query.filter(and_(models.ProductListings.id == id))

    product_listings_one = query.first()

    product_listings_one = (
        (
            product_listings_one.to_dict()
            if hasattr(product_listings_one, "to_dict")
            else vars(product_listings_one)
        )
        if product_listings_one
        else product_listings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_listings_one": product_listings_one},
    }
    return res


async def post_product_listings(
    request: Request,
    db: Session,
    raw_data: schemas.PostProductListings,
):
    farmer_profile_id: Union[int, float] = raw_data.farmer_profile_id
    title: str = raw_data.title
    price_per_unit: float = raw_data.price_per_unit
    quantity_available: Union[int, float] = raw_data.quantity_available
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "created_at_dt": created_at_dt,
        "price_per_unit": price_per_unit,
        "farmer_profile_id": farmer_profile_id,
        "quantity_available": quantity_available,
    }
    new_product_listings = models.ProductListings(**record_to_be_added)
    db.add(new_product_listings)
    db.commit()
    db.refresh(new_product_listings)
    product_listings_inserted_record = new_product_listings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_listings_inserted_record": product_listings_inserted_record},
    }
    return res


async def put_product_listings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductListingsId,
):
    id: Union[int, float] = raw_data.id
    farmer_profile_id: Union[int, float] = raw_data.farmer_profile_id
    title: str = raw_data.title
    price_per_unit: float = raw_data.price_per_unit
    quantity_available: Union[int, float] = raw_data.quantity_available
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProductListings)
    query = query.filter(and_(models.ProductListings.id == id))
    product_listings_edited_record = query.first()

    if product_listings_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "created_at_dt": created_at_dt,
            "price_per_unit": price_per_unit,
            "farmer_profile_id": farmer_profile_id,
            "quantity_available": quantity_available,
        }.items():
            setattr(product_listings_edited_record, key, value)

        db.commit()

        db.refresh(product_listings_edited_record)

        product_listings_edited_record = (
            product_listings_edited_record.to_dict()
            if hasattr(product_listings_edited_record, "to_dict")
            else vars(product_listings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_listings_edited_record": product_listings_edited_record},
    }
    return res


async def delete_product_listings_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ProductListings)
    query = query.filter(and_(models.ProductListings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        product_listings_deleted = record_to_delete.to_dict()
    else:
        product_listings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_listings_deleted": product_listings_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    role: str = raw_data.role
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

    record_to_be_added = {"role": role, "email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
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
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJkZWF0aHdpc2hlcjM1QGdtYWlsLmNvbSIsICJ1c2VyX2lkIjogImFjZDU5YjkwN2NiMDQ1ZTJhNjc4ZWM3YWZiZjk4ZGNhIiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMTQiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogIkRlYXRoV2lzaGVyMCIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc3ODQ2ODYyMywgImV4cGlyeV90aW1lIjogMTc3ODQ2ODYyM3399YQT-uSgTosU4a5P-35c12wWlrMWj7G58ib2_HKzBWIMqf7qPAudjngOKqcTeYT_-wq4KoWq_ydlITYIDi0O",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_9e269cf4fef3496eb8c2e2297b666e7b",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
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

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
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

    secret_key = """y0TxE4o9llaRy0Pr4Lufz9glZDhY9tXWHMfDGmZyTtY="""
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


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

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

    secret_key = """y0TxE4o9llaRy0Pr4Lufz9glZDhY9tXWHMfDGmZyTtY="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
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


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """y0TxE4o9llaRy0Pr4Lufz9glZDhY9tXWHMfDGmZyTtY=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res

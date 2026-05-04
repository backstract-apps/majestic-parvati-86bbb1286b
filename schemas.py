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


class FarmerProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    farm_name: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadFarmerProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    farm_name: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductListings(BaseModel):
    farmer_profile_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    price_per_unit: Optional[float]=None
    quantity_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProductListings(BaseModel):
    farmer_profile_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    price_per_unit: Optional[float]=None
    quantity_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    listing_id: Optional[Union[int, float]]=None
    buyer_user_id: Optional[Union[int, float]]=None
    quantity_ordered: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    listing_id: Optional[Union[int, float]]=None
    buyer_user_id: Optional[Union[int, float]]=None
    quantity_ordered: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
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



class PostOrders(BaseModel):
    listing_id: Optional[Union[int, float]]=None
    buyer_user_id: Optional[Union[int, float]]=None
    quantity_ordered: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: Union[int, float] = Field(...)
    listing_id: Optional[Union[int, float]]=None
    buyer_user_id: Optional[Union[int, float]]=None
    quantity_ordered: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFarmerProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    farm_name: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFarmerProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    farm_name: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductListings(BaseModel):
    farmer_profile_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    price_per_unit: Optional[Any]=None
    quantity_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductListingsId(BaseModel):
    id: Union[int, float] = Field(...)
    farmer_profile_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    price_per_unit: Optional[Any]=None
    quantity_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    role: str = Field(..., max_length=100)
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

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFarmerProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_farmer_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFarmerProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_farmer_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductListingsIdQueryParams(BaseModel):
    """Query parameter validation for get_product_listings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductListingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_listings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

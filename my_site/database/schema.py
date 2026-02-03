from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import StatusChoices
from datetime import date, datetime


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoices
    avatar: Optional[str]

class UserLoginSchema(BaseModel):
    username: str
    password: str


class UserProfileOutputSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoices
    avatar: Optional[str]
    date_register: date


class CategoryInputSchema(BaseModel):
    category_image: str
    category_name: str


class CategoryOutSchema(BaseModel):
    id: int
    category_image: str
    category_name: str


class SubCategoryInputSchema(BaseModel):
    subcategory_name: str
    category_name: str
    category_id: int


class SubCategoryOutSchema(BaseModel):
    id: int
    subcategory_name: str
    category_name: str
    category_id: int


class ProductInputSchema(BaseModel):
    product_name: str
    price: int
    article: int
    description: str
    subcategory_id: int
    product_video: str


class ProductOutSchema(BaseModel):
    id: int
    product_name: str
    price: int
    article: int
    description: str
    subcategory_id: int
    product_video: str
    created_date: datetime


class ProductImageInputSchema(BaseModel):
    product_id: int
    image: str


class ProductImageOutSchema(BaseModel):
    id: int
    product_id: int
    image: str


class ReviewInputSchema(BaseModel):
    user_id: int
    products_id: int
    rating: int
    text: str


class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    products_id: int
    rating: int
    text: str
    created_date: datetime


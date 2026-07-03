from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, EmailStr, Field


# ---- Auth ----

class RegisterIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)
    full_name: str = ""


class LoginIn(BaseModel):
    email: EmailStr
    password: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: int
    email: EmailStr
    full_name: str

    model_config = {"from_attributes": True}


# ---- Portfolio ----

DEFAULT_SECTION_ORDER = ["about", "skills", "experience", "projects", "education", "contact"]


def default_portfolio_data() -> dict:
    return {
        "hero": {"name": "", "headline": "", "tagline": "", "location": ""},
        "about": "",
        "skills": [],
        "experience": [],
        "education": [],
        "projects": [],
        "socials": {"github": "", "linkedin": "", "website": "", "email": "", "phone": ""},
        "contact_enabled": True,
    }


class PortfolioCreate(BaseModel):
    title: str = "My Portfolio"
    slug: str = Field(pattern=r"^[a-z0-9](?:[a-z0-9-]{1,60}[a-z0-9])?$")


class PortfolioUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = Field(default=None, pattern=r"^[a-z0-9](?:[a-z0-9-]{1,60}[a-z0-9])?$")
    theme: Optional[str] = None
    data: Optional[dict[str, Any]] = None
    section_order: Optional[list[str]] = None
    is_published: Optional[bool] = None


class PortfolioOut(BaseModel):
    id: int
    slug: str
    title: str
    theme: str
    data: dict
    section_order: list
    is_published: bool
    updated_at: datetime

    model_config = {"from_attributes": True}


class PublicPortfolioOut(BaseModel):
    slug: str
    title: str
    theme: str
    data: dict
    section_order: list


# ---- Contact ----

class ContactIn(BaseModel):
    sender_name: str = Field(max_length=255)
    sender_email: EmailStr
    message: str = Field(min_length=1, max_length=5000)
    website: str = ""  # honeypot — must stay empty


class ContactMessageOut(BaseModel):
    id: int
    sender_name: str
    sender_email: str
    message: str
    created_at: datetime

    model_config = {"from_attributes": True}


# ---- Analytics ----

class AnalyticsOut(BaseModel):
    total_views: int
    views_by_day: list[dict]
    top_referrers: list[dict]

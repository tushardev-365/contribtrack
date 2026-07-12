from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from supabase import AuthApiError

from ..deps import Supabase

router = APIRouter(prefix="/auth", tags=["auth"])


class Credentials(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    user_id: str
    access_token: str | None


@router.post("/signup", response_model=TokenResponse, status_code=201)
async def signup(creds: Credentials, db: Supabase) -> TokenResponse:
    try:
        result = await db.auth.sign_up(
            {"email": creds.email, "password": creds.password}
        )
    except AuthApiError as exc:
        raise HTTPException(status_code=400, detail=exc.message) from exc
    if result.user is None:
        raise HTTPException(status_code=400, detail="signup failed")
    return TokenResponse(
        user_id=result.user.id,
        access_token=result.session.access_token if result.session else None,
    )


@router.post("/login", response_model=TokenResponse)
async def login(creds: Credentials, db: Supabase) -> TokenResponse:
    try:
        result = await db.auth.sign_in_with_password(
            {"email": creds.email, "password": creds.password}
        )
    except AuthApiError as exc:
        raise HTTPException(status_code=401, detail=exc.message) from exc
    if result.user is None or result.session is None:
        raise HTTPException(status_code=401, detail="login failed")
    return TokenResponse(
        user_id=result.user.id, access_token=result.session.access_token
    )

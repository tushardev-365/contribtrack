from typing import Annotated

from fastapi import Depends, Header, HTTPException

from supabase import AsyncClient

from .supabase_client import new_client


async def get_anon_client() -> AsyncClient:
    return await new_client()


async def get_user_client(
    authorization: Annotated[str | None, Header()] = None,
) -> AsyncClient:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=401, detail="missing bearer token")
    return await new_client(authorization.split(" ", 1)[1])


Supabase = Annotated[AsyncClient, Depends(get_anon_client)]
UserSupabase = Annotated[AsyncClient, Depends(get_user_client)]

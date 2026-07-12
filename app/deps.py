from typing import Annotated

from fastapi import Depends

from supabase import AsyncClient

from .supabase_client import get_supabase

Supabase = Annotated[AsyncClient, Depends(get_supabase)]

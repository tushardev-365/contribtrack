from supabase import AsyncClient, create_async_client

from .config import get_settings

_client: AsyncClient | None = None


async def get_supabase() -> AsyncClient:
    global _client
    if _client is None:
        settings = get_settings()
        if not settings.supabase_url or not settings.supabase_key:
            raise RuntimeError(
                "SUPABASE_URL and SUPABASE_KEY must be set (see .env.example)"
            )
        _client = await create_async_client(
            settings.supabase_url, settings.supabase_key
        )
    return _client

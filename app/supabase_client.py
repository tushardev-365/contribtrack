from supabase import AsyncClient, AsyncClientOptions, create_async_client

from .config import get_settings


async def new_client(access_token: str | None = None) -> AsyncClient:
    """Create a fresh client per request.

    A shared client is not safe here: auth calls store the session on the
    client, silently switching the postgrest role for later requests.
    """
    settings = get_settings()
    if not settings.supabase_url or not settings.supabase_key:
        raise RuntimeError(
            "SUPABASE_URL and SUPABASE_KEY must be set (see .env.example)"
        )
    options = None
    if access_token:
        options = AsyncClientOptions(
            headers={"Authorization": f"Bearer {access_token}"}
        )
    return await create_async_client(
        settings.supabase_url, settings.supabase_key, options=options
    )

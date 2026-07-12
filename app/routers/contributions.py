from fastapi import APIRouter, HTTPException

from ..db_types import PublicContributions
from ..deps import Supabase
from ..models import ContributionIn

router = APIRouter(prefix="/contributions", tags=["contributions"])


@router.get("", response_model=list[PublicContributions])
async def list_contributions(
    db: Supabase,
    org: str | None = None,
    status: str | None = None,
) -> list[PublicContributions]:
    query = db.table("contributions").select("*").order("opened_on", desc=True)
    if org:
        query = query.eq("org", org)
    if status:
        query = query.eq("status", status)
    result = await query.execute()
    return [PublicContributions.model_validate(row) for row in result.data]


@router.post("", response_model=PublicContributions, status_code=201)
async def create_contribution(
    payload: ContributionIn,
    db: Supabase,
) -> PublicContributions:
    # Ideally this would pass a generated PublicContributionsInsert TypedDict
    # straight to insert(), but supabase-py's insert() only accepts JSON-simple
    # values (supabase-py #1443), so dates are serialized up front instead.
    result = (
        await db.table("contributions")
        .insert(payload.model_dump(mode="json", exclude_none=True))
        .execute()
    )
    return PublicContributions.model_validate(result.data[0])


@router.patch("/{contribution_id}", response_model=PublicContributions)
async def update_status(
    contribution_id: int,
    status: str,
    db: Supabase,
) -> PublicContributions:
    result = (
        await db.table("contributions")
        .update({"status": status})
        .eq("id", contribution_id)
        .execute()
    )
    if not result.data:
        raise HTTPException(status_code=404, detail="contribution not found")
    return PublicContributions.model_validate(result.data[0])

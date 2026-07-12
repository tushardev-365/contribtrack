from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from supabase import AsyncClient

from ..models import Contribution, ContributionIn
from ..supabase_client import get_supabase

router = APIRouter(prefix="/contributions", tags=["contributions"])

Supabase = Annotated[AsyncClient, Depends(get_supabase)]


@router.get("", response_model=list[Contribution])
async def list_contributions(
    db: Supabase,
    org: str | None = None,
    status: str | None = None,
) -> list[Contribution]:
    query = db.table("contributions").select("*").order("opened_on", desc=True)
    if org:
        query = query.eq("org", org)
    if status:
        query = query.eq("status", status)
    result = await query.execute()
    return [Contribution.model_validate(row) for row in result.data]


@router.post("", response_model=Contribution, status_code=201)
async def create_contribution(
    payload: ContributionIn,
    db: Supabase,
) -> Contribution:
    result = (
        await db.table("contributions")
        .insert(payload.model_dump(mode="json", exclude_none=True))
        .execute()
    )
    return Contribution.model_validate(result.data[0])


@router.patch("/{contribution_id}", response_model=Contribution)
async def update_status(
    contribution_id: int,
    status: str,
    db: Supabase,
) -> Contribution:
    result = (
        await db.table("contributions")
        .update({"status": status})
        .eq("id", contribution_id)
        .execute()
    )
    if not result.data:
        raise HTTPException(status_code=404, detail="contribution not found")
    return Contribution.model_validate(result.data[0])

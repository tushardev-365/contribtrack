from datetime import date
from typing import Literal

from pydantic import BaseModel

ContributionKind = Literal["issue", "pr", "comment", "review"]
ContributionStatus = Literal["open", "merged", "closed", "draft"]


class ContributionIn(BaseModel):
    org: str
    repo: str
    kind: ContributionKind
    number: int
    title: str
    url: str
    status: ContributionStatus = "open"
    opened_on: date | None = None
    notes: str | None = None


class Contribution(ContributionIn):
    id: int

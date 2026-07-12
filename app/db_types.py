from __future__ import annotations

import datetime
import uuid
from typing import (
    Annotated,
    Literal,
    TypeAlias,
    TypedDict,
)

from pydantic import BaseModel, Field
from typing_extensions import NotRequired

NetRequestStatus: TypeAlias = Literal["PENDING", "SUCCESS", "ERROR"]

RealtimeEqualityOp: TypeAlias = Literal[
    "eq",
    "neq",
    "lt",
    "lte",
    "gt",
    "gte",
    "in",
    "like",
    "ilike",
    "is",
    "match",
    "imatch",
    "isdistinct",
]

RealtimeAction: TypeAlias = Literal["INSERT", "UPDATE", "DELETE", "TRUNCATE", "ERROR"]

StorageBuckettype: TypeAlias = Literal["STANDARD", "ANALYTICS", "VECTOR"]

AuthFactorType: TypeAlias = Literal["totp", "webauthn", "phone"]

AuthFactorStatus: TypeAlias = Literal["unverified", "verified"]

AuthAalLevel: TypeAlias = Literal["aal1", "aal2", "aal3"]

AuthCodeChallengeMethod: TypeAlias = Literal["s256", "plain"]

AuthOneTimeTokenType: TypeAlias = Literal[
    "confirmation_token",
    "reauthentication_token",
    "recovery_token",
    "email_change_token_new",
    "email_change_token_current",
    "phone_change_token",
]

AuthOauthRegistrationType: TypeAlias = Literal["dynamic", "manual"]

AuthOauthAuthorizationStatus: TypeAlias = Literal[
    "pending", "approved", "denied", "expired"
]

AuthOauthResponseType: TypeAlias = Literal["code"]

AuthOauthClientType: TypeAlias = Literal["public", "confidential"]


class PublicContributions(BaseModel):
    attachment_path: str | None = Field(alias="attachment_path")
    created_at: datetime.datetime = Field(alias="created_at")
    id: int = Field(alias="id")
    kind: str = Field(alias="kind")
    notes: str | None = Field(alias="notes")
    number: int = Field(alias="number")
    opened_on: datetime.date | None = Field(alias="opened_on")
    org: str = Field(alias="org")
    repo: str = Field(alias="repo")
    status: str = Field(alias="status")
    title: str = Field(alias="title")
    url: str = Field(alias="url")
    user_id: uuid.UUID = Field(alias="user_id")


class PublicContributionsInsert(TypedDict):
    attachment_path: NotRequired[Annotated[str | None, Field(alias="attachment_path")]]
    created_at: NotRequired[Annotated[datetime.datetime, Field(alias="created_at")]]
    id: NotRequired[Annotated[int, Field(alias="id")]]
    kind: Annotated[str, Field(alias="kind")]
    notes: NotRequired[Annotated[str | None, Field(alias="notes")]]
    number: Annotated[int, Field(alias="number")]
    opened_on: NotRequired[Annotated[datetime.date | None, Field(alias="opened_on")]]
    org: Annotated[str, Field(alias="org")]
    repo: Annotated[str, Field(alias="repo")]
    status: NotRequired[Annotated[str, Field(alias="status")]]
    title: Annotated[str, Field(alias="title")]
    url: Annotated[str, Field(alias="url")]
    user_id: NotRequired[Annotated[uuid.UUID, Field(alias="user_id")]]


class PublicContributionsUpdate(TypedDict):
    attachment_path: NotRequired[Annotated[str | None, Field(alias="attachment_path")]]
    created_at: NotRequired[Annotated[datetime.datetime, Field(alias="created_at")]]
    id: NotRequired[Annotated[int, Field(alias="id")]]
    kind: NotRequired[Annotated[str, Field(alias="kind")]]
    notes: NotRequired[Annotated[str | None, Field(alias="notes")]]
    number: NotRequired[Annotated[int, Field(alias="number")]]
    opened_on: NotRequired[Annotated[datetime.date | None, Field(alias="opened_on")]]
    org: NotRequired[Annotated[str, Field(alias="org")]]
    repo: NotRequired[Annotated[str, Field(alias="repo")]]
    status: NotRequired[Annotated[str, Field(alias="status")]]
    title: NotRequired[Annotated[str, Field(alias="title")]]
    url: NotRequired[Annotated[str, Field(alias="url")]]
    user_id: NotRequired[Annotated[uuid.UUID, Field(alias="user_id")]]

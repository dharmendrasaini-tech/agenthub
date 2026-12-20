from pydantic import BaseModel, StringConstraints, ConfigDict
from typing import Literal, Annotated
from datetime import datetime


class IssueCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    agent_id: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    category: Literal["MOBILE_DEVICE", "MICRO_ATM_APP", "BIOMETRIC_DEVICE"]
    description: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]
    registered_by: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class IssueAssign(BaseModel):
    model_config = ConfigDict(extra="forbid")
    assigned_to: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class IssueResolve(BaseModel):
    model_config = ConfigDict(extra="forbid")
    resolution_notes: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]


class IssueResponse(BaseModel):
    id: int
    agent_id: str
    branch_code: str
    category: str
    description: str
    registered_by: str
    registered_at: datetime
    status: str
    assigned_to: str | None
    resolution_notes: str | None
    resolved_by: str | None
    resolved_at: datetime | None

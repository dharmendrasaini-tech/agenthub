from pydantic import BaseModel, StringConstraints, Field, ConfigDict
from typing import Annotated


class AgentCreate(BaseModel):
    agent_id: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    full_name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    mobile_number: Annotated[str, StringConstraints(strip_whitespace=True, pattern=r"^[6-9]\d{9}$")]
    branch_office_id: Annotated[int, Field(gt=0)]


class AgentUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    full_name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)] = None
    mobile_number: Annotated[str, StringConstraints(strip_whitespace=True, pattern=r"^[6-9]\d{9}$")] = None
    branch_office_id: Annotated[int, Field(gt=0)] = None


class AgentResponse(BaseModel):
    id: int
    agent_id: str
    full_name: str
    mobile_number: str
    branch_office_id: int

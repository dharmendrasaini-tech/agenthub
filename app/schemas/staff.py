from pydantic import BaseModel, StringConstraints, ConfigDict
from typing import Annotated, Literal


class StaffCreate(BaseModel):
    employee_id: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    full_name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    role: Literal["EXECUTIVE", "OFFICER"]


class StaffUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    full_name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)] = None
    role: Literal["EXECUTIVE", "OFFICER"] = None


class StaffResponse(BaseModel):
    id: int
    employee_id: str
    full_name: str
    role: Literal["EXECUTIVE", "OFFICER"]

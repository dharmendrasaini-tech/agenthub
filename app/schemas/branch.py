from pydantic import BaseModel, StringConstraints
from typing import Annotated



class BranchCreate(BaseModel):
    branch_code: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    branch_name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class BranchResponse(BaseModel):
    id: int
    branch_code: str
    branch_name: str


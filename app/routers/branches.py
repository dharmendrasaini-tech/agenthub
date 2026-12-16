from fastapi import APIRouter, HTTPException, Path
from app.repositories import branches as branch_repo
from app.schemas.branch import BranchResponse
from typing import Annotated

router = APIRouter(prefix="/branches",tags= ["branches"])


@router.get("", response_model=list[BranchResponse])
def list_branches():
    return branch_repo.get_all_branches()


@router.get("/{branch_id}", response_model=BranchResponse)
def get_branch(branch_id: Annotated[int, Path(gt=0)]):

    branch = branch_repo.get_branch_by_id(branch_id)

    if branch is None:
        raise HTTPException(status_code=404, detail="Branch not found")

    return branch







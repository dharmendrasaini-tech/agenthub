from fastapi import APIRouter, Path, HTTPException
from app.schemas.issue import IssueAssign, IssueCreate, IssueResolve, IssueResponse
from typing import Annotated, Literal
from app.repositories import issues as issue_repo


router = APIRouter(prefix="/issues", tags=["Issues"])


@router.get("/{issue_id}", response_model=IssueResponse)
def get_issue_by_id(issue_id: Annotated[int, Path(gt=0)]):

    issue = issue_repo.get_issue_by_id(issue_id)

    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")

    return issue


@router.get("", response_model= list[IssueResponse])
def list_issues(status: Literal["REGISTERED","IN_PROGRESS","RESOLVED"] | None=None, assigned_to: str | None=None):

    return issue_repo.get_all_issues(status, assigned_to)



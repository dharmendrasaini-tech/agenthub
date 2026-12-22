from fastapi import APIRouter, Path, HTTPException
from app.schemas.issue import IssueAssign, IssueCreate, IssueResolve, IssueResponse
from typing import Annotated
from app.repositories import issues as issue_repo

router = APIRouter(prefix="/issues", tags=["Issues"])


@router.get("/{issue_id}", response_model=IssueResponse)
def get_issue_by_id(issue_id: Annotated[int, Path(gt=0)]):

    issue = issue_repo.get_issue_by_id(issue_id)

    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")

    return issue

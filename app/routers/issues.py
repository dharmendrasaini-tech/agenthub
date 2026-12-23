from fastapi import APIRouter, Path, HTTPException
from app.schemas.issue import IssueAssign, IssueCreate, IssueResolve, IssueResponse
from typing import Annotated, Literal
from app.repositories import issues as issue_repo
from app.exceptions import InvalidReferenceError, IssueNotFoundError, ActionNotAllowedError
from app.services import issues as issue_service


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


@router.post("", status_code=201, response_model=IssueResponse)
def create_issue(issue_data: IssueCreate):

    try:
        return issue_service.create_issue(issue_data.model_dump())

    except InvalidReferenceError as error:
        raise HTTPException(status_code=400, detail=str(error))


@router.patch("/{issue_id}/assignment", response_model=IssueResponse)
def assign_issue(issue_id: Annotated[int, Path(gt=0)], assignment: IssueAssign):

    try:
        return issue_service.assign_issue(issue_id, assignment.assigned_to)

    except IssueNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    except InvalidReferenceError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except ActionNotAllowedError as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.patch("/{issue_id}/start", response_model=IssueResponse)
def start_issue(issue_id: Annotated[int, Path(gt=0)]):

    try:
        return issue_service.start_issue(issue_id)

    except IssueNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    except ActionNotAllowedError as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.patch("/{issue_id}/resolve", response_model=IssueResponse)
def resolve_issue(issue_id: Annotated[int, Path(gt=0)], resolution_notes: IssueResolve):

    try:
        return issue_service.resolve_issue(issue_id, resolution_notes.resolution_notes)

    except IssueNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    except ActionNotAllowedError as error:
        raise HTTPException(status_code=409, detail=str(error))

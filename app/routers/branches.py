from fastapi import APIRouter, HTTPException, Path
from app.repositories import branches as branch_repo, agents as agent_repo
from app.schemas.branch import BranchResponse, BranchCreate, BranchUpdate
from app.schemas.agent import AgentResponse
from typing import Annotated
import psycopg.errors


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


@router.post("", response_model=BranchResponse, status_code=201)
def create_branch(branch_data: BranchCreate):

    branch_data_dict = branch_data.model_dump()

    try:
        created_branch = branch_repo.insert_branch(branch_data_dict)

    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="Branch code already exists.")

    return created_branch


@router.patch("/{branch_id}", response_model=BranchResponse)
def update_branch(branch_id: Annotated[int, Path(gt=0)], branch_data: BranchUpdate):

    branch_data_dict = branch_data.model_dump()

    updated_branch = branch_repo.update_branch(branch_id, branch_data_dict)

    if updated_branch is None:
        raise HTTPException(status_code=404, detail="Branch not found")

    return updated_branch


@router.get("/{branch_id}/agents", response_model=list[AgentResponse])
def list_agents_by_branch_id(branch_id: Annotated[int, Path(gt=0)]):

    branch = branch_repo.get_branch_by_id(branch_id)

    if branch is None:
        raise HTTPException(status_code=404, detail="Branch not found")

    agents = agent_repo.get_agents_by_branch_id(branch_id)

    return agents

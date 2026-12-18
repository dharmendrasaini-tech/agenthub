from fastapi import APIRouter, Path, HTTPException
from app.schemas.agent import AgentResponse, AgentCreate, AgentUpdate
from app.repositories import agents as agents_repo
from typing import Annotated
import psycopg.errors


router = APIRouter(prefix="/agents", tags=["Field Agents"])


@router.get("", response_model=list[AgentResponse])
def list_agents():
    return agents_repo.get_all_agents()


@router.get("/{agent_id}", response_model=AgentResponse)
def get_agent(agent_id: Annotated[str, Path(min_length=1)]):

    agent = agents_repo.get_agent_by_agent_id(agent_id)

    if agent is None:
        raise HTTPException(status_code=404, detail="Agent not found")

    return agent


@router.post("", status_code=201, response_model=AgentResponse)
def create_agent(agent_data: AgentCreate):

    agent_data_dict = agent_data.model_dump()

    try:
        created_agent = agents_repo.insert_agent(agent_data_dict)

    # Agent id already exists
    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="Agent id already exists.")

    # branch_office_id points to a branch that doesn't exist (FOREIGN KEY)
    except psycopg.errors.ForeignKeyViolation:
        raise HTTPException(status_code=400, detail="Branch office does not exist.")

    return created_agent


@router.patch("/{agent_id}", response_model=AgentResponse)
def update_agent(agent_id: Annotated[str, Path(min_length=1)], agent_data: AgentUpdate):

    agent_data_dict = agent_data.model_dump(exclude_unset=True)

    if not agent_data_dict:
        raise HTTPException(status_code=400, detail="No fields to update.")

    try:
        updated_agent = agents_repo.update_agent(agent_id, agent_data_dict)

    except psycopg.errors.ForeignKeyViolation:
        raise HTTPException(status_code=400, detail="Branch office does not exist.")

    if updated_agent is None:
        raise HTTPException(status_code=404, detail="Agent not found")

    return updated_agent

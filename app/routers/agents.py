from fastapi import APIRouter, Path, HTTPException
from app.schemas.agent import AgentResponse
from app.repositories import agents as agents_repo
from typing import Annotated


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



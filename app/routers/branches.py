from fastapi import APIRouter
from app.repositories.branches import get_all_branches
from app.schemas.branch import BranchResponse

router = APIRouter(prefix="/branches",tags= ["branches"])


@router.get("", response_model=list[BranchResponse])
def list_branches():
    return get_all_branches()









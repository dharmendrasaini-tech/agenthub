from fastapi import APIRouter

router = APIRouter(prefix="/branches",tags= ["branches"])


@router.get("")
def list_branches():
    return []








from fastapi import FastAPI, Depends
from app.config import settings
from app.routers.branches import router as branches_router
from app.routers.health import router as health_router
from app.routers.agents import router as agent_router
from app.routers.staff import router as staff_router
from app.routers.issues import router as issue_router
from app.routers.auth import router as auth_router
from app.dependencies import get_current_user





app = FastAPI(title=settings.app_name)

app.include_router(branches_router, dependencies=[Depends(get_current_user)])

app.include_router(health_router) 

app.include_router(agent_router, dependencies=[Depends(get_current_user)])

app.include_router(staff_router, dependencies=[Depends(get_current_user)])

app.include_router(issue_router, dependencies=[Depends(get_current_user)])

app.include_router(auth_router)



from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm

from app.exceptions import InvalidCredentialsError
from app.schemas.auth import TokenResponse, UserResponse
from app.services import auth as auth_service
from app.dependencies import get_current_user



router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse)
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]):

    try:
        token = auth_service.login(form.username, form.password)

    except InvalidCredentialsError as error:
        raise HTTPException(status_code=401, detail=str(error), headers={"WWW-Authenticate": "Bearer"})


    return {"access_token": token, "token_type": "bearer"}




@router.get("/me", response_model=UserResponse)
def get_me(user: Annotated[dict, Depends(get_current_user)]):
    return user
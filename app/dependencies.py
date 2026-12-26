from typing import Annotated

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

from app.repositories import users as user_repo
from app.security import read_access_token


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    login_error = HTTPException(
        status_code=401,
        detail="Please login again",
        headers={"WWW-Authenticate": "Bearer"},
    )

    employee_id =  read_access_token(token)

    if employee_id is None:
        raise login_error


    user = user_repo.get_user_by_employee_id(employee_id)

    if user is None or not user["is_active"]:
        raise login_error


    return user


def require_admin(user: Annotated[dict, Depends(get_current_user)]):


    if not user["role"] == "ADMIN":
        raise HTTPException(status_code=403, detail="Only an admin can do this")

    return user





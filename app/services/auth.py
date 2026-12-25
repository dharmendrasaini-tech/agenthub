from app.exceptions import InvalidCredentialsError
from app.repositories import users as user_repo
from app.security import create_access_token, verify_password

def login(employee_id: str, password: str):

    user = user_repo.get_user_by_employee_id(employee_id)

    if not user:
        raise InvalidCredentialsError("User id or password is incorrect.")

    verified = verify_password(password, user["password_hash"])

    if not verified:
        raise InvalidCredentialsError("User id or password is incorrect.")

    if not user["is_active"]:
        raise InvalidCredentialsError("User id or password is incorrect.")

    token = create_access_token(user["employee_id"])

    return token
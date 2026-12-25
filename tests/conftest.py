import pytest

from app.dependencies import get_current_user
from app.main import app


@pytest.fixture
def logged_in():
    fake_user = {
        "employee_id": "EMP001",
        "full_name": "Karan Veer",
        "role": "ADMIN",
        "is_active": True,
    }

    def fake_current_user():
        return fake_user

    app.dependency_overrides[get_current_user] = fake_current_user
    yield
    app.dependency_overrides.clear()
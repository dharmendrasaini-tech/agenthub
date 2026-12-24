from datetime import datetime, timedelta, timezone

import jwt

from app.config import settings
from app.security import (
    create_access_token,
    hash_password,
    read_access_token,
    verify_password,
)


def test_verify_password_correct():
    # Arrange
    password_hash = hash_password("mango123")

    # Act
    result = verify_password("mango123", password_hash)

    # Assert
    assert result is True


def test_verify_password_wrong():
    # Arrange
    password_hash = hash_password("mango123")

    # Act
    result = verify_password("apple123", password_hash)

    # Assert
    assert result is False


def test_hash_does_not_contain_password():
    # Arrange
    password = "mango123"
    password_hash = hash_password(password)

    # Act and Assert
    assert password not in password_hash


def test_same_password_gives_different_hashes():
    # Arrange
    password = "apple1234"

    passwordhash1 = hash_password(password)
    passwordhash2 = hash_password(password)

    assert passwordhash1 != passwordhash2


def test_read_access_token_valid():
    # Arrange
    token = create_access_token("EMP001")

    # Act
    result = read_access_token(token)

    # Assert
    assert result == "EMP001"


def test_read_access_token_changed():
    # Arrange
    token = create_access_token("EMP999")

    # Act
    result = read_access_token(token + "x")

    # Assert
    assert result is None


def test_read_access_token_expired():
    # Arrange
    expired_at = datetime.now(timezone.utc) - timedelta(minutes=1)
    payload = {"sub": "EMP001", "exp": expired_at}
    token = jwt.encode(payload, settings.jwt_secret_key, algorithm="HS256")

    # Act
    result = read_access_token(token)

    # Assert
    assert result is None


def test_read_access_token_wrong_key():
    # Arrange
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=1)
    payload = {"sub": "EMP001", "exp": expires_at}
    token = jwt.encode(payload, "this-is-not-our-secret-key-but-a-guess", algorithm="HS256")

    # Act
    result = read_access_token(token)

    # Assert
    assert result is None

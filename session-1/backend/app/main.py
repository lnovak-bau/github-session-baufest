from datetime import datetime, timedelta, timezone
import os

import jwt
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel


app = FastAPI(
    title="FastAPI JWT Demo",
    version="1.0.0",
    description="Web API de ejemplo con autenticacion JWT y refresh token.",
)


# Credenciales de ejemplo solicitadas para el caso de uso.
VALID_USERNAME = "admin"
VALID_PASSWORD = "admin123"

SECRET_KEY = os.getenv("JWT_SECRET_KEY", "change-this-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_SECONDS = 300
REFRESH_TOKEN_EXPIRE_SECONDS = 3600


class LoginRequest(BaseModel):
    username: str
    password: str


class RefreshRequest(BaseModel):
    refresh_token: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    refresh_token: str


def create_token(subject: str, expires_in: int, token_type: str) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": subject,
        "type": token_type,
        "iat": now,
        "exp": now + timedelta(seconds=expires_in),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="El token ha expirado.",
        ) from exc
    except jwt.PyJWTError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalido.",
        ) from exc


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/auth/token", response_model=TokenResponse)
def login(data: LoginRequest) -> TokenResponse:
    if data.username != VALID_USERNAME or data.password != VALID_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales invalidas.",
        )

    access_token = create_token(
        subject=data.username,
        expires_in=ACCESS_TOKEN_EXPIRE_SECONDS,
        token_type="access",
    )
    refresh_token = create_token(
        subject=data.username,
        expires_in=REFRESH_TOKEN_EXPIRE_SECONDS,
        token_type="refresh",
    )

    return TokenResponse(
        access_token=access_token,
        expires_in=ACCESS_TOKEN_EXPIRE_SECONDS,
        refresh_token=refresh_token,
    )


@app.post("/auth/refresh", response_model=TokenResponse)
def refresh(data: RefreshRequest) -> TokenResponse:
    payload = decode_token(data.refresh_token)
    if payload.get("type") != "refresh":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Se requiere un refresh token valido.",
        )

    username = payload.get("sub")
    if not username:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token sin sujeto valido.",
        )

    new_access_token = create_token(
        subject=username,
        expires_in=ACCESS_TOKEN_EXPIRE_SECONDS,
        token_type="access",
    )

    # Devuelve tambien un nuevo refresh token para rotacion basica.
    new_refresh_token = create_token(
        subject=username,
        expires_in=REFRESH_TOKEN_EXPIRE_SECONDS,
        token_type="refresh",
    )

    return TokenResponse(
        access_token=new_access_token,
        expires_in=ACCESS_TOKEN_EXPIRE_SECONDS,
        refresh_token=new_refresh_token,
    )
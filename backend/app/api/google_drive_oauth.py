"""One-time, admin-protected Google Drive OAuth bootstrap for Render deployment.

The callback displays the refresh token once so the owner can store it in Render
environment variables. Never log or commit the token.
"""
import hmac
import html
import os
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from google_auth_oauthlib.flow import Flow
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer

router = APIRouter(prefix="/api/google-drive/oauth", tags=["Google Drive OAuth"])
security = HTTPBasic()

SCOPES = ["https://www.googleapis.com/auth/drive.file"]
STATE_MAX_AGE_SECONDS = 600


def _required_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise HTTPException(status_code=503, detail=f"Backend configuration is missing: {name}")
    return value


def _verify_setup_user(credentials: Annotated[HTTPBasicCredentials, Depends(security)]) -> None:
    expected_user = _required_env("GOOGLE_OAUTH_SETUP_USERNAME")
    expected_password = _required_env("GOOGLE_OAUTH_SETUP_PASSWORD")
    user_ok = hmac.compare_digest(credentials.username.encode(), expected_user.encode())
    password_ok = hmac.compare_digest(credentials.password.encode(), expected_password.encode())
    if not (user_ok and password_ok):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid setup credentials",
            headers={"WWW-Authenticate": "Basic"},
        )


def _serializer() -> URLSafeTimedSerializer:
    return URLSafeTimedSerializer(_required_env("GOOGLE_OAUTH_STATE_SECRET"), salt="energyy-drive-oauth-v1")


def _flow(state: str | None = None) -> Flow:
    client_id = _required_env("GOOGLE_DRIVE_CLIENT_ID")
    client_secret = _required_env("GOOGLE_DRIVE_CLIENT_SECRET")
    redirect_uri = _required_env("GOOGLE_OAUTH_REDIRECT_URI")
    return Flow.from_client_config(
        {
            "web": {
                "client_id": client_id,
                "client_secret": client_secret,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
            }
        },
        scopes=SCOPES,
        state=state,
        redirect_uri=redirect_uri,
    )


@router.get("/start", dependencies=[Depends(_verify_setup_user)])
def start_google_drive_oauth():
    signed_state = _serializer().dumps({"purpose": "google-drive-refresh-token"})
    flow = _flow(state=signed_state)
    authorization_url, _ = flow.authorization_url(
        access_type="offline",
        prompt="consent",
        include_granted_scopes="true",
    )
    return RedirectResponse(authorization_url, status_code=302)


@router.get("/callback", response_class=HTMLResponse)
def google_drive_oauth_callback(
    request_url: Annotated[str, Query(alias="__request_url")] = "",
):
    # The actual callback URL is read from the incoming request in the route below.
    raise HTTPException(status_code=500, detail="OAuth callback handler was not initialised")

"""One-time, admin-protected Google Drive OAuth bootstrap for Render deployment.

The callback displays the refresh token once so the owner can store it in Render
environment variables. Never log or commit the token.
"""
import hmac
import html
import logging
import os
import re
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
logger = logging.getLogger(__name__)


def _safe_error_code(value: object) -> str:
    """Return a short provider error identifier without logging response secrets."""
    if not isinstance(value, str):
        return "unknown"
    cleaned = re.sub(r"[^a-zA-Z0-9_.-]", "", value)[:80]
    return cleaned or "unknown"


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
def google_drive_oauth_callback(request: Request):
    signed_state = request.query_params.get("state", "")
    try:
        state_payload = _serializer().loads(signed_state, max_age=STATE_MAX_AGE_SECONDS)
    except (BadSignature, SignatureExpired) as exc:
        raise HTTPException(status_code=400, detail="OAuth state is invalid or expired. Start the connection again.") from exc
    if state_payload.get("purpose") != "google-drive-refresh-token":
        raise HTTPException(status_code=400, detail="Unexpected OAuth state.")

    if request.query_params.get("error"):
        raise HTTPException(status_code=400, detail="Google authorisation was cancelled or denied.")

    flow = _flow(state=signed_state)
    try:
        # Railway terminates TLS at its proxy, so the ASGI request may appear
        # as http internally even though the browser used the public HTTPS URL.
        # Rebuild the callback URL from our explicitly configured HTTPS redirect
        # URI and the original query string; never trust forwarded host headers.
        redirect_uri = _required_env("GOOGLE_OAUTH_REDIRECT_URI")
        callback_query = request.url.query
        if not callback_query:
            raise HTTPException(status_code=400, detail="OAuth callback is missing its query parameters.")
        authorization_response = f"{redirect_uri}?{callback_query}"
        flow.fetch_token(authorization_response=authorization_response)
    except HTTPException:
        raise
    except Exception as exc:
        response = getattr(exc, "response", None)
        http_status = getattr(response, "status_code", None) or getattr(exc, "status_code", None)
        oauth_error = _safe_error_code(getattr(exc, "error", None))
        logger.warning(
            "Google OAuth token exchange failed: exception_type=%s http_status=%s oauth_error=%s",
            type(exc).__name__,
            http_status if isinstance(http_status, int) else "unknown",
            oauth_error,
        )
        diagnostic = f"Google token exchange failed (type={type(exc).__name__}, http_status={http_status if isinstance(http_status, int) else 'unknown'}, oauth_error={oauth_error}). Check Railway logs for this diagnostic."
        raise HTTPException(status_code=400, detail=diagnostic) from None

    refresh_token = flow.credentials.refresh_token
    if not refresh_token:
        raise HTTPException(
            status_code=400,
            detail="Google did not return a refresh token. Revoke this app's access in your Google Account and start again with consent.",
        )

    safe_token = html.escape(refresh_token)
    page = f"""<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Energyy Decode — Drive connected</title></head>
<body style="font-family:Arial,sans-serif;max-width:720px;margin:48px auto;padding:0 20px;line-height:1.5">
<h2>Google Drive authorisation successful</h2>
<p>Copy this refresh token into the backend hosting environment variable
<code>GOOGLE_DRIVE_REFRESH_TOKEN</code>. Do not share it or commit it to GitHub.</p>
<textarea id="token" readonly style="width:100%;height:90px">{safe_token}</textarea>
<p><button onclick="navigator.clipboard.writeText(document.getElementById('token').value)">Copy refresh token</button></p>
<p>After saving it in the backend environment, remove <code>GOOGLE_OAUTH_SETUP_USERNAME</code>,
<code>GOOGLE_OAUTH_SETUP_PASSWORD</code> and <code>GOOGLE_OAUTH_STATE_SECRET</code>
from the service environment and redeploy. Keep the Drive client ID, client secret,
refresh token and redirect URI.</p>
</body></html>"""
    return HTMLResponse(
        page,
        headers={"Cache-Control": "no-store, max-age=0", "Pragma": "no-cache", "Referrer-Policy": "no-referrer"},
    )

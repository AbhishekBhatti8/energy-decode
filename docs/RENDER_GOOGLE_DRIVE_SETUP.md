# Render backend deployment and Google Drive OAuth setup

## Hosting split

- Netlify hosts the React/Vite frontend.
- Render hosts the FastAPI backend from the `backend/` directory.
- PostgreSQL will be configured separately in a later step.
- Google Drive stores private customer files; this setup does not create public sharing permissions.

## Deploy the API to Render

1. In Render, create a **New Blueprint** and connect this repository.
2. Select the `dev` branch.
3. Render detects the root `render.yaml`. Review the service name `energyy-decode-api`.
4. Add the required environment variables when prompted. Do not put secret values in GitHub.
5. Deploy. Confirm `https://YOUR-RENDER-SERVICE.onrender.com/health` returns status `ok`.

The Blueprint sets `autoDeploy: false` so later GitHub pushes do not automatically deploy without review.

## Configure Google OAuth callback

After Render gives the service its HTTPS URL, set:

```
GOOGLE_OAUTH_REDIRECT_URI=https://YOUR-RENDER-SERVICE.onrender.com/api/google-drive/oauth/callback
```

Add that exact URL under the OAuth client's **Authorised redirect URIs** in Google Cloud Console. Keep the OAuth client type as **Web application**.

Set these temporary bootstrap variables in Render:
- `GOOGLE_OAUTH_SETUP_USERNAME`: a unique admin-only username.
- `GOOGLE_OAUTH_SETUP_PASSWORD`: a long random password.
- `GOOGLE_OAUTH_STATE_SECRET`: a separate long random signing secret.

Also set the Google client ID and client secret. Keep all credentials in Render environment variables only.

## Obtain the refresh token

1. Open `https://YOUR-RENDER-SERVICE.onrender.com/api/google-drive/oauth/start` in a browser.
2. Enter the temporary setup username/password when prompted.
3. Sign in with the Google account that owns the Energyy Decode Drive folder.
4. Review and approve the Drive permission.
5. The callback page displays the refresh token once. Copy it directly into Render as `GOOGLE_DRIVE_REFRESH_TOKEN`.
6. Remove the three temporary bootstrap variables (`GOOGLE_OAUTH_SETUP_USERNAME`, `GOOGLE_OAUTH_SETUP_PASSWORD`, `GOOGLE_OAUTH_STATE_SECRET`) from Render and redeploy. Keep `GOOGLE_OAUTH_REDIRECT_URI`, client ID, client secret and refresh token.

Do not paste the refresh token into chat, GitHub, Netlify, or logs. If the token is exposed, revoke the app's access in the Google Account and generate a new one.

## Drive folders

Set `GOOGLE_DRIVE_CUSTOMER_UPLOADS_ROOT_ID` to the private customer uploads folder ID. Set `GOOGLE_DRIVE_REPORTS_ROOT_ID` to a separate private reports folder ID. The backend must be authorised by the Google account that can access these folders.

## Current limitations

This change adds the OAuth bootstrap only. It does not yet implement customer-folder creation, upload APIs, database metadata, admin dashboard, payment handling, or retention jobs. Those are later steps. OAuth callback and token acquisition must be verified on the deployed Render service before building file upload flows.

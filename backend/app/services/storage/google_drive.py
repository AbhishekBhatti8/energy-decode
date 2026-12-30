"""Private Google Drive storage adapter using the dedicated business account."""
import os
from functools import lru_cache
from io import BytesIO

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload

DRIVE_SCOPES = ["https://www.googleapis.com/auth/drive.file"]


class DriveNotConfiguredError(RuntimeError):
    pass


def _required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise DriveNotConfiguredError(f"Missing required environment variable: {name}")
    return value


@lru_cache(maxsize=1)
def get_drive_service():
    credentials = Credentials(
        token=None,
        refresh_token=_required_env("GOOGLE_DRIVE_REFRESH_TOKEN"),
        token_uri="https://oauth2.googleapis.com/token",
        client_id=_required_env("GOOGLE_DRIVE_CLIENT_ID"),
        client_secret=_required_env("GOOGLE_DRIVE_CLIENT_SECRET"),
        scopes=DRIVE_SCOPES,
    )
    return build("drive", "v3", credentials=credentials, cache_discovery=False)


def upload_private_file(*, filename: str, content_type: str, content: bytes, parent_folder_id: str) -> dict:
    """Upload privately; deliberately creates no public permission or URL."""
    if not parent_folder_id:
        raise DriveNotConfiguredError("A private destination folder ID is required.")
    media = MediaIoBaseUpload(BytesIO(content), mimetype=content_type, resumable=False)
    return get_drive_service().files().create(
        body={"name": filename, "parents": [parent_folder_id]},
        media_body=media,
        fields="id,name,mimeType,size,createdTime",
    ).execute()


def delete_drive_file(file_id: str) -> None:
    """Permanently delete a Drive file rather than moving it to Trash."""
    if not file_id:
        raise ValueError("A Drive file ID is required.")
    get_drive_service().files().delete(fileId=file_id).execute()

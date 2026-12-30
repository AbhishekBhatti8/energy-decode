# Energyy Decode — Google Drive storage V1

## Decisions
- Storage owner: dedicated Energyy Decode Google account.
- OAuth: user OAuth refresh-token flow; no service-account ownership.
- Scope: `drive.file`; the application manages files it creates.
- Files remain private. Do not create public Drive permissions or expose Drive web URLs.
- Retention: uploaded customer files and generated reports are scheduled for permanent deletion three calendar months after successful report delivery.
- Deletion failures must be retried and surfaced to an administrator.

## Upload limits
- Maximum size: 10 MiB (10 MB) per file.
- Maximum count: 10 files per submission across all upload fields.
- Allowed types: JPEG, PNG, WEBP and PDF.
- Reject empty files, unsupported MIME types, signature mismatches and executable content.
- Server-side enforcement is mandatory; client-side checks are only a usability aid.

## Current implementation status
- Server-side MIME, size, filename, signature and per-submission count validation is implemented in `app/services/storage/upload_validation.py`.
- Google Drive OAuth client adapter is implemented in `app/services/storage/google_drive.py`.
- Private upload and permanent-delete adapter functions are available.
- No public upload route is exposed yet. Customer authentication, submission ownership, database metadata, folder provisioning and retention scheduler must be implemented before customer uploads are enabled.
- Credentials and folder IDs are deployment secrets, never repository content.

## Required environment variables
See `backend/.env.example`. Never place real OAuth credentials in GitHub.

## Security requirements before public launch
1. Authenticate every upload/download request.
2. Verify the authenticated customer owns the submission.
3. Store Drive file IDs and metadata in PostgreSQL.
4. Never write customer image bytes or sensitive report content to application logs.
5. Keep Drive files private; proxy authorised downloads through the backend.
6. Start the three-month retention clock only after report delivery is confirmed.
7. Run daily cleanup, retry transient failures, and record deletion outcomes.
8. Apply request throttling and malware/content scanning before public launch.

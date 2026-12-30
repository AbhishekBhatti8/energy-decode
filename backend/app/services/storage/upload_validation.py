"""Strict validation for customer-uploaded Vastu and astrology documents."""
from dataclasses import dataclass

MAX_FILE_BYTES = 10 * 1024 * 1024
MAX_FILES_PER_SUBMISSION = 10
ALLOWED_MIME_TYPES = {"image/jpeg", "image/png", "image/webp", "application/pdf"}


@dataclass(frozen=True)
class ValidatedUpload:
    filename: str
    content_type: str
    size_bytes: int


def _matches_signature(content: bytes, content_type: str) -> bool:
    if content_type == "image/jpeg":
        return content.startswith(b"\xff\xd8\xff")
    if content_type == "image/png":
        return content.startswith(b"\x89PNG\r\n\x1a\n")
    if content_type == "image/webp":
        return len(content) >= 12 and content[:4] == b"RIFF" and content[8:12] == b"WEBP"
    if content_type == "application/pdf":
        return content.startswith(b"%PDF-")
    return False


def validate_upload(filename: str, content_type: str, content: bytes, current_file_count: int = 0) -> ValidatedUpload:
    """Validate count, declared MIME type, size and actual file signature."""
    if current_file_count < 0:
        raise ValueError("Current file count cannot be negative.")
    if current_file_count >= MAX_FILES_PER_SUBMISSION:
        raise ValueError("A maximum of 10 files is allowed per submission.")
    if not filename or not filename.strip():
        raise ValueError("A filename is required.")
    if content_type not in ALLOWED_MIME_TYPES:
        raise ValueError("Unsupported file type. Upload JPG, PNG, WEBP or PDF.")
    if not content:
        raise ValueError("Empty files are not allowed.")
    if len(content) > MAX_FILE_BYTES:
        raise ValueError("Each file must be 10 MB or smaller.")
    if not _matches_signature(content, content_type):
        raise ValueError("File contents do not match the declared file type.")
    safe_name = filename.replace("\\", "/").split("/")[-1].strip()
    if not safe_name or safe_name in {".", ".."}:
        raise ValueError("Invalid filename.")
    return ValidatedUpload(safe_name[:180], content_type, len(content))

import os
import mimetypes

from typing import Dict


def validate_upload(uploaded_file) -> Dict:

    if uploaded_file is None:

        return {
            "valid": False,
            "message": "No file uploaded."
        }

    filename = uploaded_file.name.lower()

    allowed_extensions = (
        ".csv",
        ".xlsx",
    )

    if not filename.endswith(
        allowed_extensions
    ):

        return {
            "valid": False,
            "message":
                "Only CSV and XLSX files are supported."
        }

    return {
        "valid": True,
        "message": "File validated."
    }
class InputValidationError(Exception):
    """Raised when input file validation fails."""
    pass


ALLOWED_EXTENSIONS = {".csv", ".xlsx"}
MAX_FILE_SIZE_MB = 2048

# Acceptable MIME types (real-world tolerant)
CSV_MIME_TYPES = {"text/csv", "text/plain", "application/vnd.ms-excel"}
XLSX_MIME_TYPES = {
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
}


def validate_file(path: str) -> None:
    # ---- existence ----
    if not os.path.exists(path):
        raise InputValidationError("File does not exist.")

    # ---- readability ----
    if not os.access(path, os.R_OK):
        raise InputValidationError("File is not readable.")

    # ---- extension ----
    ext = os.path.splitext(path)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise InputValidationError(f"Unsupported file type: {ext}")

    # ---- size ----
    size_mb = os.path.getsize(path) / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        raise InputValidationError("File size exceeds allowed limit.")

    # ---- MIME type ----
    mime, _ = mimetypes.guess_type(path)

    if ext == ".csv" and mime not in CSV_MIME_TYPES:
        raise InputValidationError(f"Invalid CSV MIME type: {mime}")

    if ext == ".xlsx" and mime not in XLSX_MIME_TYPES:
        raise InputValidationError(f"Invalid Excel MIME type: {mime}")

    # ---- corruption / null-byte check ----
    with open(path, "rb") as f:
        sample = f.read(1024)
        if b"\x00" in sample:
            raise InputValidationError("File appears to be binary or corrupted.")

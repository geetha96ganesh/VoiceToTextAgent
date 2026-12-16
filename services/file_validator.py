from pathlib import Path
from config.settings import settings

SUPPORTED_EXTENSIONS = {".mp3", ".wav", ".m4a", ".mp4", ".ogg", ".flac"}

def validate_audio_file(filename: str, size_bytes: int):
    extension = Path(filename).suffix.lower()
    if extension not in SUPPORTED_EXTENSIONS:
        return False, f"Unsupported file type: {extension}"
    if size_bytes <= 0:
        return False, "The uploaded file is empty."
    if size_bytes > settings.max_upload_mb * 1024 * 1024:
        return False, f"File exceeds the configured {settings.max_upload_mb} MB limit."
    return True, "Valid"

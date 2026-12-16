from dataclasses import dataclass
from pathlib import Path
import os
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

@dataclass(frozen=True)
class Settings:
    upload_dir: Path = PROJECT_ROOT / os.getenv("UPLOAD_DIR", "uploads")
    output_dir: Path = PROJECT_ROOT / os.getenv("OUTPUT_DIR", "outputs")
    log_dir: Path = PROJECT_ROOT / os.getenv("LOG_DIR", "logs")
    max_upload_mb: int = int(os.getenv("MAX_UPLOAD_MB", "500"))

    def ensure_directories(self):
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.log_dir.mkdir(parents=True, exist_ok=True)

settings = Settings()
settings.ensure_directories()

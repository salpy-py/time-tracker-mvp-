import os
import platform
from dataclasses import dataclass, field
from pathlib import Path

DEFAULT_API_URL = "https://time-tracker-mvp-production.up.railway.app"
DEFAULT_DASHBOARD_URL = "https://time-tracker-mvp-livid.vercel.app"


def detect_os_platform() -> str:
    sys_name = platform.system().lower()
    if "windows" in sys_name:
        return "windows"
    if "darwin" in sys_name:
        return "macos"
    return "linux"


@dataclass(frozen=True)
class DesktopConfig:
    api_base_url: str = field(
        default_factory=lambda: os.getenv("TRACKER_API_URL", DEFAULT_API_URL)
    )
    dashboard_url: str = field(
        default_factory=lambda: os.getenv("TRACKER_DASHBOARD_URL", DEFAULT_DASHBOARD_URL)
    )
    block_minutes: int = field(
        default_factory=lambda: int(os.getenv("TRACKER_BLOCK_MINUTES", "10"))
    )
    idle_timeout_sec: int = field(
        default_factory=lambda: int(os.getenv("TRACKER_IDLE_SECONDS", "300"))
    )
    app_dir: Path = field(default_factory=lambda: Path.home() / ".time_tracker")
    app_version: str = "1.0.0"

    @property
    def db_path(self) -> Path:
        return self.app_dir / "queue.db"

    @property
    def capture_dir(self) -> Path:
        return self.app_dir / "captures"

    @property
    def token_file(self) -> Path:
        return self.app_dir / "session_token.json"

    @property
    def lock_file(self) -> Path:
        return self.app_dir / "tracker.lock"
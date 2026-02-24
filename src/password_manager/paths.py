import os
from pathlib import Path

def base_dir() -> Path:
    """
    Where to store local data files.
    Override with environment variable PASSMAN_HOME.

    Default: ~/.passman
    """
    env = os.environ.get("PASSMAN_HOME")
    if env:
        return Path(env).expanduser()
    return Path.home() / ".passman"

BASE_DIR = base_dir()
MASTER_LOGIN_PATH = BASE_DIR / "master_login.json"
PASSWORD_FILE_PATH = BASE_DIR / "app_password.json"
LOG_FILE_PATH = BASE_DIR / "log.txt"

def ensure_data_dir() -> None:
    BASE_DIR.mkdir(parents=True, exist_ok=True)
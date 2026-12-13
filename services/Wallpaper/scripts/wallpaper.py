import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[3]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from config import load_config
import wallhaven

WALLPAPER_DIR = Path.home() / ".wallpapers"

def get_api_key() -> str:
    """Read the Wallhaven API key from the root config.json."""
    return str(load_config().get("wallhavenApiKey", ""))


def get_headers() -> dict[str, str]:
    """Return auth headers when an API key is configured."""
    api_key = get_api_key()
    return {"X-API-Key": api_key} if api_key else {}

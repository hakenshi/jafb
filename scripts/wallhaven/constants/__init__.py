import os
from pathlib import Path
from typing import Any

ENV_PATH: Path = Path(__file__).resolve().parent.parent / ".env"

WALLPAPER_DIR: Path = Path(
    os.getenv("WALLHAVEN_DIR", Path.home() / "Pictures")
).expanduser()

DB_PATH: Path = Path(
    os.getenv("WALLHAVEN_DB", Path.home() / ".local/share/wallhaven/wallpapers.db")
).expanduser()

IMAGE_EXTENSIONS: tuple[str, ...] = (
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
)

PURITY_MAP: dict[str, int] = {
    "all": 0b111,
    "sfw": 0b100,
    "sketchy": 0b010,
    "nsfw": 0b001,
    "none": 0b000,
}

CATEGORY_MAP: dict[str, int] = {
    "all": 0b111,
    "general": 0b100,
    "anime": 0b010,
    "people": 0b001,
    "none": 0b000,
}

SORTING_CHOICES: tuple[str, ...] = (
    "date_added",
    "relevance",
    "random",
    "views",
    "favorites",
    "toplist",
)

TOP_RANGE_CHOICES: tuple[str, ...] = ("1d", "3d", "1w", "1M", "3M", "6M", "1y")

COLORS: dict[str, str] = {
    "maroon": "#660000",
    "darkRed": "#990000",
    "red": "#cc0000",
    "brickRed": "#cc3333",
    "pink": "#ea4c88",
    "purple": "#993399",
    "rebeccaPurple": "#663399",
    "indigo": "#333399",
    "blue": "#0066cc",
    "cerulean": "#0099cc",
    "teal": "#66cccc",
    "lime": "#77cc33",
    "green": "#669900",
    "darkGreen": "#336600",
    "olive": "#666600",
    "darkYellow": "#999900",
    "mustard": "#cccc33",
    "yellow": "#ffff00",
    "amber": "#ffcc33",
    "orange": "#ff9900",
    "darkOrange": "#ff6600",
    "copper": "#cc6633",
    "brown": "#996633",
    "darkBrown": "#663300",
    "black": "#000000",
    "gray": "#999999",
    "lightGray": "#cccccc",
    "white": "#ffffff",
    "charcoal": "#424153",
}

default_params: dict[str, Any] = {
    "purity": "100",
    "order": "asc",
    "categories": "101",
    "sorting": "date_added",
    "atleast": "1920x1080",
    "resolutions": "1920x1080,1920x1200",
    "ratios": "16x9,16x10",
    "page": 1,
}

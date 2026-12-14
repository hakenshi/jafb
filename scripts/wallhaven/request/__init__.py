import os
from pathlib import Path
from typing import Any

import requests as r
from dotenv import load_dotenv

ENV_PATH = Path(__file__).resolve().parent.parent / ".env"

def _get_headers() -> dict[str, str]:
    load_dotenv(ENV_PATH, override=True)
    api_key = os.getenv("WALLHAVEN_API_KEY")
    return {"X-API-Key": api_key} if api_key else {}


def _serialize_wallpaper(wallpaper: dict[str, Any]) -> dict[str, Any]:
    return {
        "wallpaper_id": wallpaper["id"],
        "url": wallpaper["url"],
        "purity": wallpaper["purity"],
        "category": wallpaper["category"],
        "dimensions": {
            "x": wallpaper["dimension_x"],
            "y": wallpaper["dimension_y"],
            "resolution": wallpaper["resolution"],
        },
        "file": {
            "size": wallpaper["file_size"],
            "type": wallpaper["file_type"],
        },
        "colors": wallpaper["colors"],
        "path": wallpaper["path"],
        "thumbs": wallpaper["thumbs"],
        "tags": wallpaper.get("tags", []),
    }


def build_wallpaper_request(wallpaper_id: str) -> dict[str, Any]:
    url = f"https://wallhaven.cc/api/v1/w/{wallpaper_id}"
    response = r.get(url, headers=_get_headers(), timeout=15)
    response.raise_for_status()
    return _serialize_wallpaper(response.json()["data"])


def build_search_request(**params: Any) -> list[dict[str, Any]]:
    url = "https://wallhaven.cc/api/v1/search"
    response = r.get(url, params=params, headers=_get_headers(), timeout=15)
    response.raise_for_status()
    return [_serialize_wallpaper(w) for w in response.json()["data"]]

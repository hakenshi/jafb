import os
from typing import Any

import requests as r
from dotenv import dotenv_values, load_dotenv, set_key, unset_key

from ..constants import ENV_PATH
from ..utils import serialize_wallpaper


def _get_headers() -> dict[str, str]:
    load_dotenv(ENV_PATH, override=True)
    api_key = os.getenv("WALLHAVEN_API_KEY")
    return {"X-API-Key": api_key} if api_key else {}


def build_wallpaper_request(wallpaper_id: str) -> dict[str, Any]:
    url = f"https://wallhaven.cc/api/v1/w/{wallpaper_id}"
    response = r.get(url, headers=_get_headers(), timeout=15)
    response.raise_for_status()
    return serialize_wallpaper(response.json()["data"])


def build_search_request(**params: Any) -> dict[str, Any]:
    url = "https://wallhaven.cc/api/v1/search"
    response = r.get(url, params=params, headers=_get_headers(), timeout=15)
    response.raise_for_status()
    payload = response.json()
    return {
        "data": [serialize_wallpaper(w) for w in payload["data"]],
        "meta": payload.get("meta", {}),
    }


def manage_api_key(
    store: str | None = None,
    update: str | None = None,
    delete: bool = False,
) -> dict[str, Any]:
    ENV_PATH.touch(exist_ok=True)
    current = dotenv_values(ENV_PATH).get("WALLHAVEN_API_KEY")

    if store is not None:
        if current:
            raise ValueError(
                "WALLHAVEN_API_KEY is already stored; use --update to overwrite it."
            )
        set_key(str(ENV_PATH), "WALLHAVEN_API_KEY", store)
        return {"status": "stored"}

    if update is not None:
        set_key(str(ENV_PATH), "WALLHAVEN_API_KEY", update)
        return {"status": "updated"}

    if delete:
        unset_key(str(ENV_PATH), "WALLHAVEN_API_KEY")
        return {"status": "deleted"}

    raise ValueError("no api-key action specified")

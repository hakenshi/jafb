import requests as r

import os
from dotenv import load_dotenv

load_dotenv()

def build_request(url="https://wallhaven.cc/api/v1/search", **params):
    api_key = os.getenv("WALLHAVEN_API_KEY")
    headers = {"X-API-Key": api_key} if api_key else {}
    response = r.get(url, params=params, headers=headers, timeout=15)
    response.raise_for_status()
    data = response.json()["data"]
    return [
        {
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
        }
        for wallpaper in data
    ]




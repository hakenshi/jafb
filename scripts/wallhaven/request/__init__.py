import requests as r

import os
from dotenv import load_dotenv

load_dotenv()

def build_request(**params):
    api_key = os.getenv("WALLHAVEN_API_KEY")
    headers = {"X-API-Key": api_key} if api_key else {}
    response = r.get("https://wallhaven.cc/api/v1/search", params, headers=headers)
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


default_params = {
    "purity": "100",
    "order": "asc",
    "categories": "101",
    "sorting": "date_added",
    "atleast": "1920x1080",
    "resolutions": "1920x1080,1920x1200",
    "ratios": "16x9,16x10",
    "page": 1,
}

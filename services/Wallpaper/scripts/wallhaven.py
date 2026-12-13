from urllib.parse import urlencode

API_URL = "https://wallhaven.cc/api/v1/search"
WALLPAPER_URL = "https://wallhaven.cc/api/v1/w"

PURITY = {
    "none": "000",
    "sfw": "100",
    "sketchy": "010",
    "nsfw": "001",
    "all": "111",
}

CATEGORIES = {
    "none": "000",
    "general": "100",
    "anime": "010",
    "people": "001",
    "all": "111",
}

SORTING = (
    "date_added",
    "relevance",
    "random",
    "views",
    "favorites",
    "toplist",
)

ORDER = ("asc", "desc")

COLORS = {
    "maroon": "660000",
    "dark_red": "990000",
    "red": "cc0000",
    "brick_red": "cc3333",
    "pink": "ea4c88",
    "purple": "993399",
    "rebecca_purple": "663399",
    "indigo": "333399",
    "blue": "0066cc",
    "cerulean": "0099cc",
    "teal": "66cccc",
    "lime": "77cc33",
    "green": "669900",
    "dark_green": "336600",
    "olive": "666600",
    "dark_yellow": "999900",
    "mustard": "cccc33",
    "yellow": "ffff00",
    "amber": "ffcc33",
    "orange": "ff9900",
    "dark_orange": "ff6600",
    "copper": "cc6633",
    "brown": "996633",
    "dark_brown": "663300",
    "black": "000000",
    "gray": "999999",
    "light_gray": "cccccc",
    "white": "ffffff",
    "charcoal": "424153",
}

DEFAULT_QUERY = {
    "tagnames": [],
    "like_wallpaper_id": "",
    "purity": PURITY["sfw"],
    "categories": CATEGORIES["all"],
    "sorting": "date_added",
    "order": "desc",
    "top_range": "1M",
    "atleast": "1920x1080",
    "resolutions": ["1920x1080", "1920x1200"],
    "ratios": ["16x9", "16x10"],
    "color": "",
    "page": 1,
}


def build_params(query: dict | None = None, **overrides) -> dict:
    """Convert a query dict into Wallhaven /api/v1/search query params."""
    cfg = {**DEFAULT_QUERY, **(query or {}), **overrides}

    q_parts = list(cfg["tagnames"])
    if cfg["like_wallpaper_id"]:
        q_parts.append(f"like:{cfg['like_wallpaper_id']}")

    sorting = cfg["sorting"]
    raw = {
        "q": " ".join(q_parts),
        "categories": str(cfg["categories"]),
        "purity": str(cfg["purity"]),
        "sorting": sorting,
        "order": cfg["order"],
        "topRange": cfg["top_range"] if sorting == "toplist" else "",
        "atleast": cfg["atleast"],
        "resolutions": ",".join(cfg["resolutions"]),
        "ratios": ",".join(cfg["ratios"]),
        "colors": str(cfg["color"]).lstrip("#"),
        "page": cfg["page"],
    }
    return {k: v for k, v in raw.items() if v}


def build_search_url(query: dict | None = None, **overrides) -> str:
    """Build the full encoded Wallhaven search URL."""
    params = build_params(query, **overrides)
    return f"{API_URL}?{urlencode(params)}"

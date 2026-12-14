from pathlib import Path
from typing import Any

from ..constants import IMAGE_EXTENSIONS, WALLPAPER_DIR


def resolve_bitmask(value: str, bit_map: dict[str, int], field_name: str) -> str:
    cleaned = value.strip()
    if len(cleaned) == 3 and set(cleaned) <= {"0", "1"}:
        return cleaned

    parts = [part.strip().lower() for part in cleaned.split(",") if part.strip()]
    if not parts:
        raise ValueError(f"invalid {field_name} value: {value!r}")

    mask = 0
    for part in parts:
        if part not in bit_map:
            valid = ", ".join(bit_map)
            raise ValueError(
                f"invalid {field_name} value {part!r}; expected a 3-bit mask or names from: {valid}"
            )
        mask |= bit_map[part]

    return f"{mask:03b}"


def serialize_wallpaper(
    wallpaper: dict[str, Any],
    *,
    colors: list[str] | None = None,
    tags: list[dict[str, Any]] | None = None,
    thumbs: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return {
        "wallpaper_id": wallpaper.get("wallpaper_id", wallpaper.get("id", "")),
        "url": wallpaper.get("url", ""),
        "purity": wallpaper.get("purity", "sfw"),
        "category": wallpaper.get("category", "general"),
        "dimensions": {
            "x": wallpaper.get("dimension_x", wallpaper.get("width", 0)),
            "y": wallpaper.get("dimension_y", wallpaper.get("height", 0)),
            "resolution": wallpaper.get("resolution", ""),
        },
        "file": {
            "size": wallpaper.get("file_size", 0),
            "type": wallpaper.get("file_type", ""),
        },
        "colors": colors if colors is not None else wallpaper.get("colors", []),
        "path": wallpaper.get("path", ""),
        "thumbs": thumbs if thumbs is not None else wallpaper.get("thumbs", {}),
        "tags": tags if tags is not None else wallpaper.get("tags", []),
    }


def extract_wallpaper_id(path: Path) -> str:
    stem = path.stem
    if stem.startswith("wallhaven-"):
        return stem.removeprefix("wallhaven-")
    return stem


def find_local_wallpaper(
    wallpaper_ref: str,
    directory: Path = WALLPAPER_DIR,
) -> Path | None:
    direct_path = Path(wallpaper_ref).expanduser()
    if direct_path.is_file():
        return direct_path.resolve()

    in_dir = directory / wallpaper_ref
    if in_dir.is_file():
        return in_dir.resolve()

    if not directory.exists():
        return None

    for prefix in (f"wallhaven-{wallpaper_ref}", wallpaper_ref):
        for ext in IMAGE_EXTENSIONS:
            candidate = directory / f"{prefix}{ext}"
            if candidate.is_file():
                return candidate.resolve()

    return None

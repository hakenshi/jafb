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


    stem = path.stem
    if stem.startswith("wallhaven-"):
        return stem.removeprefix("wallhaven-")
    return stem


def list_local_wallpapers(directory: Path = WALLPAPER_DIR) -> list[dict[str, Any]]:
    if not directory.exists():
        return []

    items: list[dict[str, Any]] = []
    for entry in sorted(directory.iterdir()):
        if not entry.is_file() or entry.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        mime_type, _ = mimetypes.guess_type(entry.name)
        items.append(
            {
                "wallpaper_id": _extract_wallpaper_id(entry),
                "name": entry.name,
                "path": str(entry.resolve()),
                "file": {
                    "size": entry.stat().st_size,
                    "type": mime_type or f"image/{entry.suffix.lstrip('.').lower()}",
                },
            }
        )

    return items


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

    candidates = (f"wallhaven-{wallpaper_ref}", wallpaper_ref)
    for prefix in candidates:
        for ext in IMAGE_EXTENSIONS:
            candidate = directory / f"{prefix}{ext}"
            if candidate.is_file():
                return candidate.resolve()

    return None


def download_wallpaper(
    wallpaper_id: str,
    directory: Path = WALLPAPER_DIR,
) -> dict[str, Any]:
    existing = find_local_wallpaper(wallpaper_id, directory=directory)
    if existing is not None and existing.stat().st_size > 0:
        return {
            "wallpaper_id": wallpaper_id,
            "path": str(existing),
            "already_exists": True,
        }

    data = build_wallpaper_request(wallpaper_id)
    image_url: str = data["path"]
    ext = Path(urlparse(image_url).path).suffix or ".jpg"

    directory.mkdir(parents=True, exist_ok=True)
    dest = directory / f"wallhaven-{wallpaper_id}{ext}"
    tmp_dest = dest.with_suffix(f"{dest.suffix}.part")

    with requests.get(image_url, stream=True, timeout=30) as response:
        response.raise_for_status()
        with tmp_dest.open("wb") as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)

    tmp_dest.replace(dest)

    return {
        "wallpaper_id": wallpaper_id,
        "path": str(dest.resolve()),
        "url": image_url,
        "already_exists": False,
    }


def _ensure_awww_daemon(timeout: float = 2.0) -> None:
    check = subprocess.run(
        ["awww", "query"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    if check.returncode == 0:
        return

    subprocess.Popen(
        ["awww-daemon"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )

    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        probe = subprocess.run(
            ["awww", "query"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
        if probe.returncode == 0:
            return
        time.sleep(0.1)

    raise RuntimeError("awww-daemon did not become ready in time")


def apply_wallpaper_awww(
    wallpaper_path: Path,
    transition_type: str = "grow",
    transition_fps: int = 60,
    transition_duration: float = 1.0,
) -> None:
    _ensure_awww_daemon()
    subprocess.run(
        [
            "awww",
            "img",
            str(wallpaper_path),
            "--transition-type",
            transition_type,
            "--transition-fps",
            str(transition_fps),
            "--transition-duration",
            str(transition_duration),
        ],
        check=True,
    )


def apply_pywal_theme(wallpaper_path: Path) -> dict[str, Any]:
    image = pywal.image.get(str(wallpaper_path))
    colors = pywal.colors.get(image)
    pywal.sequences.send(colors)
    pywal.export.every(colors)
    try:
        pywal.reload.env()
    except Exception:
        pass
    return colors


def set_wallpaper(
    wallpaper_ref: str,
    directory: Path = WALLPAPER_DIR,
) -> dict[str, Any]:
    wallpaper_path = find_local_wallpaper(wallpaper_ref, directory=directory)
    if wallpaper_path is None:
        downloaded = download_wallpaper(wallpaper_ref, directory=directory)
        wallpaper_path = Path(downloaded["path"])

    apply_wallpaper_awww(wallpaper_path)
    colors = apply_pywal_theme(wallpaper_path)

    return {
        "wallpaper": str(wallpaper_path),
        "colors": colors,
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

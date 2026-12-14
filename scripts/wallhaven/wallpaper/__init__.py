import mimetypes
import subprocess
import time
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import pywal
import requests

from ..constants import DB_PATH, IMAGE_EXTENSIONS, WALLPAPER_DIR
from ..db import query_wallpapers, register_local_file, save_wallpaper
from ..request import build_wallpaper_request
from ..utils import extract_wallpaper_id, find_local_wallpaper


def list_local_wallpapers(
    params: dict[str, Any] | None = None,
    directory: Path = WALLPAPER_DIR,
    db_path: Path = DB_PATH,
) -> dict[str, Any]:
    if directory.exists():
        for entry in sorted(directory.iterdir()):
            if not entry.is_file() or entry.suffix.lower() not in IMAGE_EXTENSIONS:
                continue
            mime_type, _ = mimetypes.guess_type(entry.name)
            register_local_file(
                wallpaper_id=extract_wallpaper_id(entry),
                local_path=str(entry.resolve()),
                file_size=entry.stat().st_size,
                file_type=mime_type or f"image/{entry.suffix.lstrip('.').lower()}",
                db_path=db_path,
            )

    return query_wallpapers(params=params, db_path=db_path)


def download_wallpaper(
    wallpaper_id: str,
    directory: Path = WALLPAPER_DIR,
    db_path: Path = DB_PATH,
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
    save_wallpaper(data, str(dest.resolve()), db_path=db_path)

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

import json
import sqlite3
from pathlib import Path
from typing import Any

from ..constants import DB_PATH
from ..utils import serialize_wallpaper

PURITY_NAMES = ("sfw", "sketchy", "nsfw")
CATEGORY_NAMES = ("general", "anime", "people")

SCHEMA = """
CREATE TABLE IF NOT EXISTS wallpapers (
    wallpaper_id TEXT PRIMARY KEY,
    path TEXT NOT NULL,
    url TEXT DEFAULT '',
    purity TEXT DEFAULT 'sfw',
    category TEXT DEFAULT 'general',
    width INTEGER DEFAULT 0,
    height INTEGER DEFAULT 0,
    resolution TEXT DEFAULT '',
    file_size INTEGER DEFAULT 0,
    file_type TEXT DEFAULT '',
    thumbs_json TEXT DEFAULT '{}',
    added_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS tags (
    tag_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    alias TEXT DEFAULT '',
    purity TEXT DEFAULT 'sfw'
);
CREATE TABLE IF NOT EXISTS wallpaper_tags (
    wallpaper_id TEXT NOT NULL REFERENCES wallpapers(wallpaper_id) ON DELETE CASCADE,
    tag_id INTEGER NOT NULL REFERENCES tags(tag_id) ON DELETE CASCADE,
    PRIMARY KEY (wallpaper_id, tag_id)
);
CREATE TABLE IF NOT EXISTS wallpaper_colors (
    wallpaper_id TEXT NOT NULL REFERENCES wallpapers(wallpaper_id) ON DELETE CASCADE,
    hex TEXT NOT NULL,
    PRIMARY KEY (wallpaper_id, hex)
);
"""


def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    return conn


def save_wallpaper(
    wallpaper: dict[str, Any],
    local_path: str,
    db_path: Path = DB_PATH,
) -> None:
    dims = wallpaper.get("dimensions", {})
    file_info = wallpaper.get("file", {})
    wid = wallpaper["wallpaper_id"]

    with get_connection(db_path) as conn:
        conn.execute(
            """
            INSERT OR REPLACE INTO wallpapers
            (wallpaper_id, path, url, purity, category, width, height, resolution, file_size, file_type, thumbs_json)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                wid,
                local_path,
                wallpaper.get("url", ""),
                wallpaper.get("purity", "sfw"),
                wallpaper.get("category", "general"),
                int(dims.get("x", 0) or 0),
                int(dims.get("y", 0) or 0),
                dims.get("resolution", ""),
                int(file_info.get("size", 0) or 0),
                file_info.get("type", ""),
                json.dumps(wallpaper.get("thumbs", {})),
            ),
        )
        for tag in wallpaper.get("tags", []):
            if tag.get("id") is None:
                continue
            conn.execute(
                "INSERT OR REPLACE INTO tags (tag_id, name, alias, purity) VALUES (?, ?, ?, ?)",
                (int(tag["id"]), tag.get("name", ""), tag.get("alias", ""), tag.get("purity", "sfw")),
            )
            conn.execute(
                "INSERT OR IGNORE INTO wallpaper_tags (wallpaper_id, tag_id) VALUES (?, ?)",
                (wid, int(tag["id"])),
            )
        for color in wallpaper.get("colors", []):
            conn.execute(
                "INSERT OR IGNORE INTO wallpaper_colors (wallpaper_id, hex) VALUES (?, ?)",
                (wid, color.lstrip("#").lower()),
            )


def register_local_file(
    wallpaper_id: str,
    local_path: str,
    file_size: int,
    file_type: str,
    db_path: Path = DB_PATH,
) -> None:
    with get_connection(db_path) as conn:
        conn.execute(
            "INSERT OR IGNORE INTO wallpapers (wallpaper_id, path, file_size, file_type) VALUES (?, ?, ?, ?)",
            (wallpaper_id, local_path, file_size, file_type),
        )


def query_wallpapers(
    params: dict[str, Any] | None = None,
    db_path: Path = DB_PATH,
) -> dict[str, Any]:
    params = params or {}
    page = max(1, int(params.get("page", 1) or 1))
    where, values = [], []

    for key, col, names in (("purity", "w.purity", PURITY_NAMES), ("categories", "w.category", CATEGORY_NAMES)):
        if mask := params.get(key):
            allowed = [n for bit, n in zip(str(mask), names) if bit == "1"]
            if not allowed:
                return {"data": [], "meta": {"current_page": page, "last_page": 1, "per_page": 24, "total": 0, "seed": params.get("seed")}}
            where.append(f"{col} IN ({','.join('?' * len(allowed))})")
            values.extend(allowed)

    if color := params.get("colors"):
        where.append("EXISTS (SELECT 1 FROM wallpaper_colors c WHERE c.wallpaper_id = w.wallpaper_id AND c.hex = ?)")
        values.append(str(color).lstrip("#").lower())

    for token in str(params.get("q") or "").split():
        neg = token.startswith("-")
        term = f"%{token.lstrip('+-').lower()}%"
        op = "NOT EXISTS" if neg else "EXISTS"
        where.append(
            f"{op} (SELECT 1 FROM wallpaper_tags wt JOIN tags t ON t.tag_id = wt.tag_id "
            "WHERE wt.wallpaper_id = w.wallpaper_id AND (lower(t.name) LIKE ? OR lower(t.alias) LIKE ?))"
        )
        values.extend([term, term])

    where_sql = f"WHERE {' AND '.join(where)}" if where else ""
    order = "ASC" if str(params.get("order", "desc")).lower() == "asc" else "DESC"
    order_sql = "ORDER BY RANDOM()" if params.get("sorting") == "random" else f"ORDER BY w.added_at {order}"
    offset = (page - 1) * 24

    with get_connection(db_path) as conn:
        all_rows = [
            r for r in conn.execute(f"SELECT w.* FROM wallpapers w {where_sql} {order_sql}", values).fetchall()
            if Path(r["path"]).is_file()
        ]
        total = len(all_rows)
        rows = all_rows[offset : offset + 24]
        results = []
        for r in rows:
            wid = r["wallpaper_id"]
            colors = [f"#{c['hex']}" for c in conn.execute("SELECT hex FROM wallpaper_colors WHERE wallpaper_id = ?", (wid,))]
            tags = [dict(t) for t in conn.execute(
                "SELECT t.tag_id AS id, t.name, t.alias, t.purity FROM tags t JOIN wallpaper_tags wt ON wt.tag_id = t.tag_id WHERE wt.wallpaper_id = ?",
                (wid,),
            )]
            results.append(
                serialize_wallpaper(
                    dict(r),
                    colors=colors,
                    tags=tags,
                    thumbs=json.loads(r["thumbs_json"] or "{}"),
                )
            )
        return {
            "data": results,
            "meta": {
                "current_page": page,
                "last_page": max(1, -(-total // 24)),
                "per_page": 24,
                "total": total,
                "seed": params.get("seed"),
            },
        }

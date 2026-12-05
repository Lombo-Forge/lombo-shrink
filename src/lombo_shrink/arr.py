"""Ask Sonarr and Radarr to rescan the titles a swap changed, so they see the smaller file at once.

Each app lists its titles with their folders; a swapped file belongs to the title whose folder holds it. Paths are
compared as the apps see the library (LOMBO_SHRINK_ARR_LIBRARY_DIR), standard library only.
"""

import json
import urllib.request
from typing import Any

from .config import Config

LISTING = {"sonarr": "series", "radarr": "movie"}


def _command(kind: str, item_id: int) -> dict[str, Any]:
    if kind == "sonarr":
        return {"name": "RefreshSeries", "seriesId": item_id}
    return {"name": "RefreshMovie", "movieIds": [item_id]}


def _call(url: str, key: str, path: str, body: dict[str, Any] | None = None) -> Any:
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(  # noqa: S310 - config.py only accepts http(s) URLs
        url + path, data, {"X-Api-Key": key, "Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=15) as resp:  # noqa: S310
        return json.load(resp)


def check(url: str, key: str) -> str | None:
    """None when the app answers and accepts the key, else why not (for doctor)."""
    try:
        _call(url, key, "/api/v3/system/status")
    except (OSError, ValueError) as err:
        return f"{url}: {err}"
    return None


def rescan(cfg: Config, paths: list[str]) -> str | None:
    """Rescan each title holding one of the swapped paths (relative to the library). None, or a note on what failed."""
    root = cfg.arr_library_dir.rstrip("/") + "/"
    todo = [root + p.lstrip("/") for p in paths]
    problems: list[str] = []
    for kind, url, key in cfg.arr_apps:
        if not todo:
            break
        try:
            for item in _call(url, key, f"/api/v3/{LISTING[kind]}"):
                folder = (item.get("path") or "").rstrip("/") + "/"
                mine = [p for p in todo if folder != "/" and p.startswith(folder)]
                if mine:
                    _call(url, key, "/api/v3/command", _command(kind, item["id"]))
                    todo = [p for p in todo if p not in mine]
        except (OSError, ValueError, KeyError, TypeError) as err:  # one app down never stops the others
            problems.append(f"{kind} {url}: {type(err).__name__}")
    if todo:
        problems.append(f"{len(todo)} file(s) match no Sonarr or Radarr title")
    return "rescan: " + "; ".join(problems) if problems else None

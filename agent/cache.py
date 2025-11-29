import json
import logging
from typing import Dict

from .config import PR_CACHE_PATH


def load_pr_cache() -> Dict[str, Dict[str, str]]:
    """Load cached pull request data from disk."""

    if not PR_CACHE_PATH.exists():
        return {}

    try:
        with PR_CACHE_PATH.open("r", encoding="utf-8") as cache_file:
            data = json.load(cache_file)
    except (OSError, json.JSONDecodeError) as exc:
        logging.warning("Failed to load PR cache from %s: %s", PR_CACHE_PATH, exc)
        return {}

    if not isinstance(data, dict):
        logging.warning("PR cache at %s is not a JSON object; ignoring.", PR_CACHE_PATH)
        return {}

    normalized: Dict[str, Dict[str, str]] = {}
    for url, entry in data.items():
        if not isinstance(entry, dict):
            continue
        url_str = str(url)
        title = entry.get("title") or ""
        description = entry.get("description") or ""
        normalized[url_str] = {
            "title": title,
            "url": url_str,
            "description": description,
        }
    return normalized


def write_pr_cache(cache: Dict[str, Dict[str, str]]) -> None:
    """Persist cached pull request data to disk."""

    try:
        PR_CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
        with PR_CACHE_PATH.open("w", encoding="utf-8") as cache_file:
            json.dump(cache, cache_file, indent=2, ensure_ascii=True)
    except OSError as exc:
        logging.warning("Failed to write PR cache to %s: %s", PR_CACHE_PATH, exc)


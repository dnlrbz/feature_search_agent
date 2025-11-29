from typing import Dict, List, Set

from bs4 import BeautifulSoup

from .cache import load_pr_cache, write_pr_cache
from .config import DEFAULT_GITHUB_PR_LIST_URL
from .github_fetch import fetch_html, fetch_pull_request_description


def search_github_repository(
    github_pr_list_url: str = DEFAULT_GITHUB_PR_LIST_URL,
) -> List[Dict[str, str]]:
    """Fetch the GitHub PR listing page and return descriptive feature PR data."""

    html = fetch_html(github_pr_list_url)
    soup = BeautifulSoup(html, "html.parser")
    anchors = soup.select('a[data-hovercard-type="pull_request"]')

    cache = load_pr_cache()
    seen_urls: Set[str] = set()
    filtered_results: List[Dict[str, str]] = []

    for anchor in anchors:
        href = anchor.get("href")
        if not href:
            continue

        url = href if href.startswith("http") else f"https://github.com{href}"

        if url in seen_urls:
            continue
        seen_urls.add(url)

        title = anchor.get_text(strip=True)
        if not title or "feat" not in title.lower():
            continue

        cached_entry = cache.get(url)
        if cached_entry:
            cached_title = cached_entry.get("title") or title
            cached_description = cached_entry.get("description") or ""
            if cached_title != cached_entry.get("title"):
                cache[url]["title"] = cached_title
            entry = {
                "title": cached_title,
                "url": url,
                "description": cached_description,
            }
        else:
            description = fetch_pull_request_description(url) or ""
            entry = {"title": title, "url": url, "description": description}
            cache[url] = entry

        filtered_results.append(entry)

    if not filtered_results:
        raise RuntimeError(
            "No pull request links containing 'feat' were found on the GitHub listing page."
        )

    write_pr_cache(cache)

    return filtered_results


import logging
from typing import Optional

import requests
from bs4 import BeautifulSoup

from .config import REQUEST_HEADERS, REQUEST_TIMEOUT


def fetch_html(url: str) -> str:
    """Fetch HTML content from the provided URL, raising on failure."""

    try:
        response = requests.get(url, headers=REQUEST_HEADERS, timeout=REQUEST_TIMEOUT)
    except requests.RequestException as exc:
        raise RuntimeError(f"Failed to retrieve URL {url}: {exc}") from exc

    if response.status_code != 200:
        raise RuntimeError(
            f"GitHub responded with status {response.status_code} for URL {url}"
        )

    return response.text


def fetch_pull_request_description(pr_url: str) -> Optional[str]:
    """Retrieve the first pull request comment body as a description."""

    try:
        response = requests.get(
            pr_url,
            headers=REQUEST_HEADERS,
            timeout=REQUEST_TIMEOUT,
        )
    except requests.RequestException as exc:
        logging.warning("Failed to fetch PR page at %s: %s", pr_url, exc)
        return None

    if response.status_code != 200:
        logging.warning(
            "GitHub responded with status %s for PR URL %s",
            response.status_code,
            pr_url,
        )
        return None

    soup = BeautifulSoup(response.text, "html.parser")
    comment_body = soup.find("div", class_="comment-body")
    if not comment_body:
        logging.info("No comment-body found on PR page %s", pr_url)
        return None

    text = comment_body.get_text(separator="\n", strip=True)
    return text or None


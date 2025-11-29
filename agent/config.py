from pathlib import Path

DEFAULT_GITHUB_PR_LIST_URL = (
    "https://github.com/angular/angular/pulls?q=is%3Apr+feat+is%3Aopen"
)
USER_AGENT = "FeatureScoutAngularAgent/1.0"
REQUEST_TIMEOUT = 10
REQUEST_HEADERS = {
    "User-Agent": USER_AGENT,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}
PR_CACHE_PATH = Path(__file__).with_name("pr_cache.json")


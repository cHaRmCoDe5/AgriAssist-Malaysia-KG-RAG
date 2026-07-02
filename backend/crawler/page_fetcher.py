import time
import requests
from pathlib import Path
from urllib.parse import urlparse

FILTERED_URLS_PATH = Path("data/urls/filtered_urls.txt")
RAW_HTML_DIR = Path("data/raw_html")


def read_urls() -> list[str]:
    """Read filtered URLs from text file."""
    if not FILTERED_URLS_PATH.exists():
        raise FileNotFoundError(f"Missing file: {FILTERED_URLS_PATH}")

    urls = FILTERED_URLS_PATH.read_text(encoding="utf-8").splitlines()
    return [url.strip() for url in urls if url.strip()]


def create_filename(url: str, index: int) -> str:
    """Create safe filename for each downloaded page."""
    parsed = urlparse(url)
    path = parsed.path.replace("/", "_").replace("\\", "_")
    query = parsed.query.replace("=", "-").replace("&", "_")

    filename = f"page_{index:03d}{path}"

    if query:
        filename += f"_{query}"

    return filename[:150] + ".html"


def fetch_page(url: str) -> str:
    """Download one page."""
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return response.text


def save_page(html: str, filename: str) -> Path:
    """Save page HTML to raw_html folder."""
    RAW_HTML_DIR.mkdir(parents=True, exist_ok=True)

    output_path = RAW_HTML_DIR / filename
    output_path.write_text(html, encoding="utf-8")

    return output_path


def fetch_all_pages(limit: int | None = 10) -> None:
    """
    Fetch multiple pages.

    limit=10 means fetch only first 10 pages for testing.
    Later we can change it to None to fetch all pages.
    """
    urls = read_urls()

    if limit:
        urls = urls[:limit]

    print(f"Total URLs to fetch: {len(urls)}")

    for index, url in enumerate(urls, start=1):
        try:
            print(f"[{index}/{len(urls)}] Fetching: {url}")

            html = fetch_page(url)
            filename = create_filename(url, index)
            saved_path = save_page(html, filename)

            print(f"Saved: {saved_path}")

            time.sleep(1)

        except Exception as error:
            print(f"Failed: {url}")
            print(f"Error: {error}")


if __name__ == "__main__":
    fetch_all_pages(limit=20)
import requests
from pathlib import Path

URL = "https://www.doa.gov.my/index.php/pages/view/1053?mid=12"

RAW_HTML_PATH = Path("data/raw_html/raw_page.html")


def scrape_website(url: str = URL) -> str:
    """Download HTML from the website."""
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return response.text


def save_html(html: str, path: Path = RAW_HTML_PATH) -> None:
    """Save downloaded HTML into local file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    print("Scraping website...")

    html = scrape_website()
    save_html(html)

    print("Scraping completed.")
    print(f"Saved to: {RAW_HTML_PATH}")
    print(f"HTML length: {len(html)} characters")
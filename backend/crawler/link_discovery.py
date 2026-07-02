import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from pathlib import Path

BASE_URL = "https://www.doa.gov.my"
START_URL = "https://www.doa.gov.my/index.php/pages/view/1053?mid=12"
OUTPUT_PATH = Path("data/urls/discovered_urls.txt")


def is_internal_url(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.netloc in ["", "www.doa.gov.my", "doa.gov.my"]


def discover_links(start_url: str = START_URL) -> list[str]:
    response = requests.get(start_url, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    links = set()

    for tag in soup.find_all("a", href=True):
        href = tag["href"].strip()

        if not href:
            continue

        full_url = urljoin(BASE_URL, href)

        if is_internal_url(full_url):
            links.add(full_url)

    return sorted(links)


def save_links(links: list[str]) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text("\n".join(links), encoding="utf-8")


if __name__ == "__main__":
    print("Discovering links from DOA website...")

    links = discover_links()
    save_links(links)

    print(f"Total links discovered: {len(links)}")
    print(f"Saved to: {OUTPUT_PATH}")

    print("\nPreview:")
    for link in links[:10]:
        print("-", link)
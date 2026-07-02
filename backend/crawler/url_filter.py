from pathlib import Path

DISCOVERED_URLS_PATH = Path("data/urls/discovered_urls.txt")
FILTERED_URLS_PATH = Path("data/urls/filtered_urls.txt")


KEYWORDS = [
    "skim",
    "pensijilan",
    "pertanian",
    "padi",
    "bantuan",
    "program",
    "khidmat",
    "kursus",
    "mygap",
    "myorganic",
]


def is_useful_url(url: str) -> bool:
    url_lower = url.lower()

    if ".pdf" in url_lower:
        return False

    if "switch_language" in url_lower:
        return False

    if "announcements" in url_lower:
        return False

    if "edirectory" in url_lower:
        return False

    if "/pages/view/" not in url_lower:
        return False

    return True


def filter_urls() -> list[str]:
    urls = DISCOVERED_URLS_PATH.read_text(encoding="utf-8").splitlines()

    filtered_urls = []

    for url in urls:
        if is_useful_url(url):
            filtered_urls.append(url)

    return sorted(set(filtered_urls))


def save_filtered_urls(urls: list[str]) -> None:
    FILTERED_URLS_PATH.write_text("\n".join(urls), encoding="utf-8")


if __name__ == "__main__":
    filtered_urls = filter_urls()
    save_filtered_urls(filtered_urls)

    print("URL filtering completed.")
    print(f"Total filtered URLs: {len(filtered_urls)}")
    print(f"Saved to: {FILTERED_URLS_PATH}")

    print("\nPreview:")
    for url in filtered_urls[:20]:
        print("-", url)
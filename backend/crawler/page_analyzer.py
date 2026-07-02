import json
from pathlib import Path
from bs4 import BeautifulSoup

RAW_HTML_DIR = Path("data/raw_html")
OUTPUT_PATH = Path("data/page_analysis/pages.json")


def extract_text_lines(soup: BeautifulSoup) -> list[str]:
    for tag in soup(["script", "style", "noscript", "header", "footer", "nav"]):
        tag.decompose()

    text = soup.get_text(separator="\n")

    lines = []
    for line in text.splitlines():
        clean = line.strip()
        if clean and len(clean) > 2:
            lines.append(clean)

    return lines


def analyze_page(file_path: Path) -> dict:
    html = file_path.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "html.parser")

    title = soup.title.get_text(strip=True) if soup.title else ""

    headings = []
    for tag_name in ["h1", "h2", "h3"]:
        for tag in soup.find_all(tag_name):
            text = tag.get_text(strip=True)
            if text:
                headings.append(text)

    lines = extract_text_lines(soup)

    return {
        "file": str(file_path),
        "title": title,
        "headings": headings[:10],
        "content_preview": lines[:30],
        "content_length": len("\n".join(lines)),
    }


def analyze_all_pages() -> list[dict]:
    pages = []

    for file_path in sorted(RAW_HTML_DIR.glob("page_*.html")):
        page_info = analyze_page(file_path)
        pages.append(page_info)

    return pages


def save_analysis(pages: list[dict]) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(pages, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )


if __name__ == "__main__":
    pages = analyze_all_pages()
    save_analysis(pages)

    print("Page analysis completed.")
    print(f"Total pages analyzed: {len(pages)}")
    print(f"Saved to: {OUTPUT_PATH}")

    print("\nPreview:")
    for page in pages[:5]:
        print("-" * 50)
        print("File:", page["file"])
        print("Title:", page["title"])
        print("Headings:", page["headings"][:3])
        print("Content length:", page["content_length"])
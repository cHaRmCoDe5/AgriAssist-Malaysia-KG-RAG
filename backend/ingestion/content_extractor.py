import json
from pathlib import Path
from bs4 import BeautifulSoup

RAW_HTML_DIR = Path("data/raw_html")
OUTPUT_PATH = Path("data/extracted_content/smart_documents.json")

STOP_WORDS = [
    "PERKHIDMATAN",
    "INFO JABATAN",
    "AKTIVITI & SUMBER",
    "IMBAS SAYA",
    "Tel :",
    "Faks :",
    "Emel:",
]

BAD_LINES = {
    "Latar Belakang dan Sejarah",
    "Visi dan Misi",
    "Objektif dan Fungsi",
    "Carta Organisasi",
    "Perutusan Ketua Pengarah",
    "Piagam Pelanggan",
    "Polisi Jabatan",
    "Bahagian-Bahagian",
    "Lagu Rasmi",
    "Laman Utama",
    "Direktori",
}


def clean_line(text: str) -> str:
    return " ".join(text.strip().split())


def is_bad_line(line: str) -> bool:
    if not line or len(line) <= 2:
        return True

    if line in BAD_LINES:
        return True

    if "┬╗" in line:
        return True

    return False


def get_candidate_lines(soup: BeautifulSoup) -> list[str]:
    for tag in soup(["script", "style", "noscript", "header", "footer", "nav", "iframe"]):
        tag.decompose()

    lines = []

    for tag in soup.find_all(["h1", "h2", "h3", "h4", "p", "li"]):
        line = clean_line(tag.get_text(" ", strip=True))

        if is_bad_line(line):
            continue

        lines.append(line)

    seen = set()
    unique_lines = []

    for line in lines:
        if line not in seen:
            unique_lines.append(line)
            seen.add(line)

    return unique_lines


def find_article_start(lines: list[str]) -> int:
    priority_keywords = [
        "Skim",
        "myGAP",
        "myOrganic",
        "MyImport",
        "Peperiksaan",
        "Kursus",
        "Permit",
        "Lesen",
        "MS ISO",
        "Pertanyaan",
    ]

    for index, line in enumerate(lines):
        for keyword in priority_keywords:
            if keyword.lower() in line.lower():
                return index

    return 0


def trim_after_stop_words(lines: list[str]) -> list[str]:
    final_lines = []

    for line in lines:
        should_stop = False

        for stop in STOP_WORDS:
            if line.startswith(stop):
                should_stop = True
                break

        if should_stop:
            break

        final_lines.append(line)

    return final_lines


def extract_document(file_path: Path) -> dict | None:
    html = file_path.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "html.parser")

    lines = get_candidate_lines(soup)

    if len(lines) < 3:
        return None

    start_index = find_article_start(lines)
    article_lines = lines[start_index:]
    article_lines = trim_after_stop_words(article_lines)

    if len(article_lines) < 3:
        return None

    title = article_lines[0]
    content = "\n".join(article_lines)

    if len(content) < 300:
        return None

    return {
        "source_file": str(file_path),
        "title": title,
        "content": content,
        "content_length": len(content),
    }


def process_all_pages() -> list[dict]:
    documents = []

    for file_path in sorted(RAW_HTML_DIR.glob("page_*.html")):
        doc = extract_document(file_path)

        if doc:
            documents.append(doc)

    return documents


def save_documents(documents: list[dict]) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(documents, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )


if __name__ == "__main__":
    documents = process_all_pages()
    save_documents(documents)

    print("Smart content extraction completed.")
    print(f"Documents extracted: {len(documents)}")
    print(f"Saved to: {OUTPUT_PATH}")

    for doc in documents[:10]:
        print("-" * 50)
        print("Title:", doc["title"])
        print("Length:", doc["content_length"])
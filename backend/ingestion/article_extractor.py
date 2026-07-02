import json
from pathlib import Path

import trafilatura

RAW_HTML_DIR = Path("data/raw_html")
OUTPUT_FILE = Path("data/extracted_content/articles.json")


def extract_article(html: str):
    """
    Extract only the main article using Trafilatura.
    """

    extracted = trafilatura.extract(
        html,
        include_comments=False,
        include_tables=True,
        include_links=False,
        include_images=False,
        output_format="json",
    )

    if extracted is None:
        return None

    return json.loads(extracted)


def process_all_pages():

    documents = []

    html_files = sorted(RAW_HTML_DIR.glob("page_*.html"))

    print(f"\nFound {len(html_files)} HTML pages.\n")

    for html_file in html_files:

        print(f"Processing: {html_file.name}")

        html = html_file.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        article = extract_article(html)

        if article is None:
            print("   No article detected.\n")
            continue

        article["source_file"] = html_file.name

        documents.append(article)

        print("   Success\n")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(
            documents,
            f,
            indent=4,
            ensure_ascii=False
        )

    print("=" * 60)
    print("Extraction completed.")
    print(f"Articles extracted : {len(documents)}")
    print(f"Saved to : {OUTPUT_FILE}")


if __name__ == "__main__":
    process_all_pages()
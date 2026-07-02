import json
from pathlib import Path

from backend.ingestion.smart_cleaner import SmartHTMLCleaner
from backend.ingestion.main_content_extractor import MainContentExtractor
from backend.ingestion.section_extractor import SectionExtractor


RAW_HTML_DIR = Path("data/raw_html")
OUTPUT_FILE = Path("data/extracted_content/section_documents.json")

# Keep only the useful pages for current project
ALLOWED_PAGES = [
    "page_004",  # myGAP.PF
    "page_007",  # PA & APA
]


class DocumentBuilderV2:
    def __init__(self):
        self.cleaner = SmartHTMLCleaner()
        self.main_extractor = MainContentExtractor()
        self.section_extractor = SectionExtractor()

    def is_allowed_page(self, filename: str) -> bool:
        return any(page in filename for page in ALLOWED_PAGES)

    def build(self):
        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

        documents = []
        doc_count = 1

        html_files = sorted(RAW_HTML_DIR.glob("*.html"))

        for html_file in html_files:
            if not self.is_allowed_page(html_file.name):
                continue

            html = html_file.read_text(encoding="utf-8", errors="ignore")

            soup = self.cleaner.clean(html)
            main_content = self.main_extractor.extract(soup)
            sections = self.section_extractor.extract(main_content)

            for section in sections:
                title = section.get("title", "").strip()
                content = section.get("content", "").strip()

                if len(content) < 80:
                    continue

                documents.append({
                    "doc_id": f"section_doc_{doc_count:03d}",
                    "source_file": html_file.name,
                    "section_title": title,
                    "text": content,
                    "text_length": len(content),
                })

                doc_count += 1

        OUTPUT_FILE.write_text(
            json.dumps(documents, indent=4, ensure_ascii=False),
            encoding="utf-8",
        )

        print("Document Builder V2 completed.")
        print("Section documents created:", len(documents))
        print("Saved to:", OUTPUT_FILE)

        for doc in documents:
            print("-" * 60)
            print("Doc ID:", doc["doc_id"])
            print("Source:", doc["source_file"])
            print("Section:", doc["section_title"])
            print("Length:", doc["text_length"])
            print("Preview:", doc["text"][:250].replace("\n", " "))


if __name__ == "__main__":
    builder = DocumentBuilderV2()
    builder.build()
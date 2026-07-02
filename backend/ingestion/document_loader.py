import json
from pathlib import Path
from langchain_core.documents import Document

INPUT_FILE = Path("data/classified_documents/accepted_documents.json")
PREVIEW_FILE = Path("data/classified_documents/langchain_documents_preview.txt")


def load_accepted_documents() -> list[Document]:
    raw_documents = json.loads(INPUT_FILE.read_text(encoding="utf-8"))

    documents = []

    for index, item in enumerate(raw_documents, start=1):
        text = item.get("text", "").strip()
        source_file = item.get("source_file", "unknown")

        document = Document(
            page_content=text,
            metadata={
                "source": source_file,
                "doc_id": f"doc_{index:03d}",
                "type": "doa_agriculture_page",
            },
        )

        documents.append(document)

    return documents


def save_preview(documents: list[Document]) -> None:
    lines = []

    for doc in documents:
        lines.append("=" * 60)
        lines.append(f"Document ID: {doc.metadata['doc_id']}")
        lines.append(f"Source: {doc.metadata['source']}")
        lines.append("-" * 60)
        lines.append(doc.page_content[:1000])
        lines.append("")

    PREVIEW_FILE.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    documents = load_accepted_documents()
    save_preview(documents)

    print("LangChain document loading completed.")
    print(f"Total documents loaded: {len(documents)}")
    print(f"Preview saved to: {PREVIEW_FILE}")

    for doc in documents:
        print("-" * 50)
        print("Document ID:", doc.metadata["doc_id"])
        print("Source:", doc.metadata["source"])
        print("Content length:", len(doc.page_content))
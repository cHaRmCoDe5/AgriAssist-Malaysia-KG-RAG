import json
import re
from pathlib import Path

INPUT_FILE = Path("data/classified_documents/accepted_documents.json")
OUTPUT_FILE = Path("data/classified_documents/clean_documents.json")


def clean_text(text: str) -> str:
    text = text.replace("|", "\n")
    text = text.replace("||||", "\n")
    text = text.replace("\t", " ")

    text = re.sub(r"\n\s*\n+", "\n", text)
    text = re.sub(r"[ ]{2,}", " ", text)

    lines = []
    seen = set()

    for line in text.splitlines():
        line = line.strip()

        if not line:
            continue

        if set(line) <= {"|", "-"}:
            continue

        if line in seen:
            continue

        seen.add(line)
        lines.append(line)

    return "\n".join(lines)


def main():
    documents = json.loads(INPUT_FILE.read_text(encoding="utf-8"))

    cleaned_documents = []

    for index, doc in enumerate(documents, start=1):
        raw_text = doc.get("text", "")
        cleaned_text = clean_text(raw_text)

        cleaned_documents.append({
            "doc_id": f"doc_{index:03d}",
            "source_file": doc.get("source_file", "unknown"),
            "text": cleaned_text,
            "text_length": len(cleaned_text),
        })

    OUTPUT_FILE.write_text(
        json.dumps(cleaned_documents, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    print("Cleaner v2 completed.")
    print(f"Clean documents saved to: {OUTPUT_FILE}")
    print(f"Documents cleaned: {len(cleaned_documents)}")

    for doc in cleaned_documents:
        print("-" * 50)
        print("Doc ID:", doc["doc_id"])
        print("Source:", doc["source_file"])
        print("Length:", doc["text_length"])
        print("Preview:")
        print(doc["text"][:500])


if __name__ == "__main__":
    main()
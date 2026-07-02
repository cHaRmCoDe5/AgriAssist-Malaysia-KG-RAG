import json
from pathlib import Path

INPUT_FILE = Path("data/extracted_content/articles.json")
ACCEPTED_FILE = Path("data/classified_documents/accepted_documents.json")
REJECTED_FILE = Path("data/classified_documents/rejected_documents.json")

STRONG_KEEP_KEYWORDS = [
    "skim pensijilan",
    "mygap",
    "myorganic",
    "myimport",
    "peperiksaan pemakai racun",
    "permit import",
    "lesen",
    "kursus pertanian",
    "benih padi",
]

REJECT_KEYWORDS = [
    "dasar privasi",
    "terma & syarat",
    "penafian",
    "audio",
    "soalan lazim",
    "hubungi kami",
    "peta laman",
    "bilangan pelawat",
    "jumlah pelawat",
    "tarikh kemaskini",
    "portal rasmi",
]

MENU_ONLY_KEYWORDS = [
    "awam",
    "pelanggan",
    "warga",
    "oscar",
    "e-integriti",
    "direktori",
    "tender/sebutharga",
]


def is_too_short(text: str) -> bool:
    return len(text.strip()) < 300


def is_rejected(text: str) -> bool:
    text_lower = text.lower()

    for keyword in REJECT_KEYWORDS:
        if keyword in text_lower:
            return True

    menu_hits = sum(1 for keyword in MENU_ONLY_KEYWORDS if keyword in text_lower)
    if menu_hits >= 3:
        return True

    return False


def is_accepted(text: str) -> bool:
    text_lower = text.lower()

    strong_hits = sum(1 for keyword in STRONG_KEEP_KEYWORDS if keyword in text_lower)

    return strong_hits >= 1


def classify_document(doc: dict) -> str:
    text = doc.get("text", "")

    if is_too_short(text):
        return "rejected"

    if is_rejected(text):
        return "rejected"

    if is_accepted(text):
        return "accepted"

    return "rejected"


def main():
    documents = json.loads(INPUT_FILE.read_text(encoding="utf-8"))

    accepted = []
    rejected = []

    for doc in documents:
        status = classify_document(doc)

        if status == "accepted":
            accepted.append(doc)
        else:
            rejected.append(doc)

    ACCEPTED_FILE.parent.mkdir(parents=True, exist_ok=True)

    ACCEPTED_FILE.write_text(
        json.dumps(accepted, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    REJECTED_FILE.write_text(
        json.dumps(rejected, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    print("Document classification completed.")
    print(f"Accepted documents: {len(accepted)}")
    print(f"Rejected documents: {len(rejected)}")

    print("\nAccepted source files:")
    for doc in accepted:
        print("-", doc.get("source_file"))


if __name__ == "__main__":
    main()
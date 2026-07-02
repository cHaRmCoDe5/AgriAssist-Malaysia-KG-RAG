import json
import re
from pathlib import Path

INPUT_FILE = Path("data/classified_documents/clean_documents.json")
OUTPUT_FILE = Path("data/entities/entities.json")


ENTITY_TYPES = {
    "SKIM": "Certification Scheme",
    "PENSIJILAN": "Certification",
    "myGAP": "Certification Scheme",
    "myGAP.PF": "Certification Scheme",
    "PESTICIDE FREE": "Certification Feature",
    "RACUN MAKHLUK PEROSAK": "Pesticide Regulation",
    "PA": "Exam Category",
    "APA": "Exam Category",
    "KURSUS": "Training",
    "PERMIT": "Permit",
    "LESEN": "License",
    "PROSES": "Process",
    "KADAR CAJ": "Fee",
    "KADAR FI": "Fee",
    "BORANG": "Form",
    "PERMOHONAN": "Application",
    "KELAYAKAN": "Eligibility",
    "PERUNDANGAN": "Legal Requirement",
}


def guess_entity_type(entity_name: str) -> str:
    upper_name = entity_name.upper()

    for keyword, entity_type in ENTITY_TYPES.items():
        if keyword.upper() in upper_name:
            return entity_type

    return "General Concept"


def is_valid_entity(line: str) -> bool:
    if not line:
        return False

    if len(line) <= 2:
        return False

    # Removes joined headings like:
    # PengenalanKelebihanCara MemohonKadar Caj...
    if len(line) > 80:
        return False

    # Remove lines that are only symbols/numbers
    if not re.search(r"[A-Za-zÀ-ÿ]", line):
        return False

    return True


def extract_entities_from_text(text: str) -> list[dict]:
    entities = []

    lines = text.splitlines()

    for line in lines:
        line = line.strip()

        # Clean unwanted punctuation
        line = re.sub(r"[:|]+$", "", line).strip()

        if not is_valid_entity(line):
            continue

        entity = {
            "name": line,
            "type": guess_entity_type(line),
        }

        entities.append(entity)

    return entities


def main():
    documents = json.loads(INPUT_FILE.read_text(encoding="utf-8"))

    all_entities = []

    for doc in documents:
        doc_id = doc["doc_id"]
        source_file = doc["source_file"]
        text = doc["text"]

        entities = extract_entities_from_text(text)

        for entity in entities:
            entity["doc_id"] = doc_id
            entity["source_file"] = source_file

        all_entities.extend(entities)

    # Remove duplicates by entity name
    unique = {}
    for entity in all_entities:
        key = entity["name"].lower()
        if key not in unique:
            unique[key] = entity

    final_entities = list(unique.values())

    OUTPUT_FILE.write_text(
        json.dumps(final_entities, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    print("Entity extraction completed.")
    print(f"Total unique entities: {len(final_entities)}")
    print(f"Saved to: {OUTPUT_FILE}")

    for entity in final_entities:
        print("-", entity["name"], "|", entity["type"])


if __name__ == "__main__":
    main()
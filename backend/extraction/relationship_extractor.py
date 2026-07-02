import json
from pathlib import Path

ENTITIES_FILE = Path("data/entities/entities.json")
OUTPUT_FILE = Path("data/relationships/relationships.json")


def find_main_entity(entities: list[dict], doc_id: str) -> dict | None:
    doc_entities = [e for e in entities if e["doc_id"] == doc_id]

    for entity in doc_entities:
        if entity["type"] in ["Certification Scheme", "Pesticide Regulation"]:
            return entity

    return doc_entities[0] if doc_entities else None


def build_relationships(entities: list[dict]) -> list[dict]:
    relationships = []
    doc_ids = sorted(set(entity["doc_id"] for entity in entities))

    for doc_id in doc_ids:
        main_entity = find_main_entity(entities, doc_id)

        if not main_entity:
            continue

        for entity in entities:
            if entity["doc_id"] != doc_id:
                continue

            if entity["name"] == main_entity["name"]:
                continue

            relationships.append({
                "source": main_entity["name"],
                "source_type": main_entity["type"],
                "relationship": "HAS_SECTION",
                "target": entity["name"],
                "target_type": entity["type"],
                "doc_id": doc_id,
                "source_file": entity["source_file"],
            })

    return relationships


def main():
    entities = json.loads(ENTITIES_FILE.read_text(encoding="utf-8"))
    relationships = build_relationships(entities)

    OUTPUT_FILE.write_text(
        json.dumps(relationships, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    print("Relationship extraction completed.")
    print(f"Total relationships: {len(relationships)}")
    print(f"Saved to: {OUTPUT_FILE}")

    for rel in relationships:
        print(f"- {rel['source']} → {rel['relationship']} → {rel['target']}")


if __name__ == "__main__":
    main()
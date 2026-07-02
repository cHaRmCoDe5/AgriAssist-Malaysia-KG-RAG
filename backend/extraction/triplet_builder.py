import json
from pathlib import Path

RELATIONSHIPS_FILE = Path("data/relationships/relationships.json")
OUTPUT_FILE = Path("data/graph_data/triplets.json")


def build_triplets(relationships: list[dict]) -> list[dict]:
    triplets = []

    for index, rel in enumerate(relationships, start=1):
        triplets.append({
            "triplet_id": f"triplet_{index:03d}",
            "subject": rel["source"],
            "subject_type": rel["source_type"],
            "predicate": rel["relationship"],
            "object": rel["target"],
            "object_type": rel["target_type"],
            "doc_id": rel["doc_id"],
            "source_file": rel["source_file"],
        })

    return triplets


def main():
    relationships = json.loads(RELATIONSHIPS_FILE.read_text(encoding="utf-8"))
    triplets = build_triplets(relationships)

    OUTPUT_FILE.write_text(
        json.dumps(triplets, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    print("Triplet building completed.")
    print(f"Total triplets: {len(triplets)}")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
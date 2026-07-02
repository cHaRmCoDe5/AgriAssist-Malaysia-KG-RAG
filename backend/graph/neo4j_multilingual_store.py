import json
import os
from pathlib import Path

from dotenv import load_dotenv
from neo4j import GraphDatabase

from backend.graph.schema import get_node_label

load_dotenv()

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

DATA_FILE = Path("data/graph_data/triplets_multilingual.json")


class Neo4jMultilingualStore:
    def __init__(self):
        self.driver = GraphDatabase.driver(
            NEO4J_URI,
            auth=(NEO4J_USERNAME, NEO4J_PASSWORD),
        )

    def close(self):
        self.driver.close()

    def clear_database(self, tx):
        tx.run("MATCH (n) DETACH DELETE n")

    def create_triplet(self, tx, triplet: dict):
        source_label = get_node_label(triplet.get("subject_type", "General Concept"))
        object_label = get_node_label(triplet.get("object_type", "General Concept"))

        query = f"""
        MERGE (s:{source_label} {{
            name_en: $subject_en
        }})
        SET
            s.name_ms = $subject_ms,
            s.name_ta = $subject_ta,
            s.type = $subject_type,
            s.doc_id = $doc_id,
            s.source_file = $source_file

        MERGE (o:{object_label} {{
            name_en: $object_en
        }})
        SET
            o.name_ms = $object_ms,
            o.name_ta = $object_ta,
            o.type = $object_type,
            o.doc_id = $doc_id,
            o.source_file = $source_file

        MERGE (s)-[r:HAS_SECTION]->(o)
        SET
            r.predicate_ms = $predicate_ms,
            r.predicate_en = $predicate_en,
            r.predicate_ta = $predicate_ta,
            r.doc_id = $doc_id,
            r.source_file = $source_file
        """

        tx.run(
            query,
            subject_ms=triplet["subject_ms"],
            subject_en=triplet["subject_en"],
            subject_ta=triplet["subject_ta"],
            subject_type=triplet["subject_type"],
            object_ms=triplet["object_ms"],
            object_en=triplet["object_en"],
            object_ta=triplet["object_ta"],
            object_type=triplet["object_type"],
            predicate_ms=triplet["predicate_ms"],
            predicate_en=triplet["predicate_en"],
            predicate_ta=triplet["predicate_ta"],
            doc_id=triplet["doc_id"],
            source_file=triplet["source_file"],
        )

    def upload_graph(self, triplets: list[dict]):
        with self.driver.session() as session:
            print("Clearing Neo4j database...")
            session.execute_write(self.clear_database)

            print("Uploading typed multilingual graph...")
            for triplet in triplets:
                session.execute_write(self.create_triplet, triplet)


def main():
    triplets = json.loads(DATA_FILE.read_text(encoding="utf-8"))

    store = Neo4jMultilingualStore()

    try:
        store.upload_graph(triplets)
        print("=" * 60)
        print("Typed multilingual graph uploaded successfully.")
        print(f"Triplets uploaded: {len(triplets)}")
    finally:
        store.close()


if __name__ == "__main__":
    main()
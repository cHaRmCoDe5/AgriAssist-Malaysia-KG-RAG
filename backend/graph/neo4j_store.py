import json
import os
from pathlib import Path

from dotenv import load_dotenv
from neo4j import GraphDatabase

# =====================================================
# Load Environment Variables
# =====================================================

load_dotenv()

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

TRIPLETS_FILE = Path("data/graph_data/triplets.json")


class Neo4jStore:

    def __init__(self):

        self.driver = GraphDatabase.driver(
            NEO4J_URI,
            auth=(NEO4J_USERNAME, NEO4J_PASSWORD)
        )

    def close(self):
        self.driver.close()

    # -------------------------------------------------

    def create_triplet(self, tx, triplet):

        query = """
        MERGE (s:Entity {name:$subject})

        MERGE (o:Entity {name:$object})

        MERGE (s)-[r:HAS_SECTION]->(o)

        SET
            r.doc_id=$doc_id,
            r.source_file=$source_file
        """

        tx.run(
            query,
            subject=triplet["subject"],
            object=triplet["object"],
            doc_id=triplet["doc_id"],
            source_file=triplet["source_file"]
        )

    # -------------------------------------------------

    def load_triplets(self, triplets):

        with self.driver.session() as session:

            for triplet in triplets:

                session.execute_write(
                    self.create_triplet,
                    triplet
                )


def main():

    print("=" * 60)
    print("Neo4j Graph Loader")
    print("=" * 60)

    if not TRIPLETS_FILE.exists():
        print("Triplets file not found.")
        return

    triplets = json.loads(
        TRIPLETS_FILE.read_text(
            encoding="utf-8"
        )
    )

    print(f"Triplets Loaded : {len(triplets)}")

    store = Neo4jStore()

    try:

        store.load_triplets(triplets)

        print("\nGraph uploaded successfully!")

    finally:

        store.close()

    print("=" * 60)


if __name__ == "__main__":
    main()
import json
from pathlib import Path

from backend.embeddings.embedder import Embedder
from backend.vectorstore.faiss_store import FAISSStore


INPUT_FILE = Path("data/extracted_content/documents.json")


class EmbeddingBuilder:
    def __init__(self):
        self.embedder = Embedder()
        self.store = FAISSStore()

    def build(self):
        if not INPUT_FILE.exists():
            raise FileNotFoundError(f"{INPUT_FILE} not found.")

        documents = json.loads(INPUT_FILE.read_text(encoding="utf-8"))

        embeddings = []
        metadata = []

        print("=" * 60)
        print("Generating embeddings from extracted_content/documents.json...")

        for index, doc in enumerate(documents, start=1):
            text = doc.get("content", "").strip()

            if len(text) < 100:
                continue

            vector = self.embedder.embed_text(text)
            embeddings.append(vector)

            metadata.append({
                "doc_id": f"doc_{index:03d}",
                "title": doc.get("title", ""),
                "source_file": doc.get("source_file", ""),
                "text": text,
                "text_length": len(text),
            })

            print(f"Embedded: doc_{index:03d} | {doc.get('title', '')}")

        self.store.add_embeddings(embeddings, metadata)
        self.store.save()

        print("=" * 60)
        print("Embeddings rebuilt successfully.")
        print("Documents indexed:", len(metadata))
        print("Saved to: data/vectorstore")


if __name__ == "__main__":
    builder = EmbeddingBuilder()
    builder.build()
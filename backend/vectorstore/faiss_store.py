import os
import json
import faiss
import numpy as np


class FAISSStore:

    def __init__(self, dimension=1536):

        self.dimension = dimension

        self.index = faiss.IndexFlatL2(dimension)

        self.metadata = []

    def add_embeddings(self, embeddings, metadata):

        vectors = np.array(embeddings).astype("float32")

        self.index.add(vectors)

        self.metadata.extend(metadata)

    def search(self, query_embedding, top_k=5):

        query = np.array([query_embedding]).astype("float32")

        distances, indices = self.index.search(query, top_k)

        results = []

        for distance, idx in zip(distances[0], indices[0]):

            if idx < len(self.metadata):

                results.append({
                    "score": float(distance),
                    "metadata": self.metadata[idx]
                })

        return results

    def save(self, folder="data/vectorstore"):

        os.makedirs(folder, exist_ok=True)

        faiss.write_index(
            self.index,
            os.path.join(folder, "faiss.index")
        )

        with open(
            os.path.join(folder, "metadata.json"),
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.metadata,
                f,
                indent=4,
                ensure_ascii=False
            )

    def load(self, folder="data/vectorstore"):

        self.index = faiss.read_index(
            os.path.join(folder, "faiss.index")
        )

        with open(
            os.path.join(folder, "metadata.json"),
            encoding="utf-8"
        ) as f:

            self.metadata = json.load(f)


if __name__ == "__main__":

    store = FAISSStore()

    print("=" * 60)
    print("FAISS Store initialized successfully.")
    print("Dimension:", store.dimension)
from backend.embeddings.embedder import Embedder
from backend.vectorstore.faiss_store import FAISSStore


class VectorSearch:

    def __init__(self):
        self.embedder = Embedder()

        self.store = FAISSStore()

        self.store.load()

    def search(self, question: str, top_k: int = 5):

        # Never request more results than exist
        top_k = min(top_k, len(self.store.metadata))

        embedding = self.embedder.embed_text(question)

        results = self.store.search(
            embedding,
            top_k=top_k
        )

        return results


if __name__ == "__main__":

    search = VectorSearch()

    questions = [

        "How do I apply for myGAP?",

        "What is the fee for myGAP?",

        "Who is eligible for PA examination?",

        "Benefits of myGAP",

        "Contact officer for PA"

    ]

    for question in questions:

        print("\n" + "=" * 70)

        print("QUESTION:")
        print(question)

        results = search.search(question)

        print("\nVECTOR SEARCH RESULTS")
        print("-" * 70)

        if not results:
            print("No matching documents found.")
            continue

        for rank, result in enumerate(results, start=1):

            metadata = result["metadata"]

            print(f"\nRank : {rank}")
            print(f"Similarity Score : {round(result['score'],4)}")
            print(f"Document ID      : {metadata['doc_id']}")
            print(f"Source File      : {metadata['source_file']}")

            if "title" in metadata:
                print(f"Title            : {metadata['title']}")

            if "text" in metadata:
                preview = metadata["text"][:180].replace("\n", " ")
                print(f"Preview          : {preview}...")
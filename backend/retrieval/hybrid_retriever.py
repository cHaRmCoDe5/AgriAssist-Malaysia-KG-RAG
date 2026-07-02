from backend.retrieval.hybrid_graph_retriever import HybridGraphRetriever
from backend.vectorstore.vector_search import VectorSearch


class HybridRetriever:
    def __init__(self, graph_top_k: int = 5, vector_top_k: int = 2):
        self.graph_retriever = HybridGraphRetriever(top_k=graph_top_k)
        self.vector_search = VectorSearch()
        self.vector_top_k = vector_top_k

    def retrieve(self, question: str):
        graph_result = self.graph_retriever.retrieve(question)
        vector_results = self.vector_search.search(
            question=question,
            top_k=self.vector_top_k
        )

        return {
            "question": question,
            "keywords": graph_result["keywords"],
            "graph_context": graph_result["retrieved_context"],
            "vector_context": vector_results,
        }

    def close(self):
        self.graph_retriever.close()


if __name__ == "__main__":
    retriever = HybridRetriever()

    questions = [
        "How do I apply for myGAP?",
        "What is the fee for myGAP?",
        "Who is eligible for PA examination?",
    ]

    try:
        for question in questions:
            result = retriever.retrieve(question)

            print("\n" + "=" * 70)
            print("QUESTION:", result["question"])
            print("KEYWORDS:", result["keywords"])

            print("\nGRAPH CONTEXT")
            for item in result["graph_context"]:
                print(
                    f"- {item.get('main_topic_en')} → "
                    f"{item.get('section_en')} "
                    f"(Score: {item.get('retrieval_score')})"
                )

            print("\nVECTOR CONTEXT")
            for item in result["vector_context"]:
                metadata = item["metadata"]
                print(
                    f"- {metadata['doc_id']} | "
                    f"{metadata['source_file']} | "
                    f"Score: {round(item['score'], 4)}"
                )
                print("  Preview:", metadata["text"][:160].replace("\n", " "), "...")

    finally:
        retriever.close()
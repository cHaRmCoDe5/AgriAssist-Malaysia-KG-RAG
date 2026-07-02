from backend.retrieval.hybrid_retriever import HybridRetriever
from backend.rag.prompt_builder import PromptBuilder
from backend.rag.answer_generator import AnswerGenerator
from backend.rag.guardrails import RAGGuardrails
from backend.rag.citations import CitationBuilder


class KGRAGPipeline:
    def __init__(self):
        self.retriever = HybridRetriever(graph_top_k=5, vector_top_k=2)
        self.prompt_builder = PromptBuilder()
        self.answer_generator = AnswerGenerator()
        self.guardrails = RAGGuardrails()
        self.citation_builder = CitationBuilder()

    def ask(self, question: str, language: str = "English"):
        retrieval = self.retriever.retrieve(question)

        graph_results = retrieval["graph_context"]
        vector_results = retrieval["vector_context"]
        keywords = retrieval["keywords"]
        citations = self.citation_builder.build(vector_results)

        guard = self.guardrails.validate(
            question=question,
            graph_results=graph_results
        )

        if not guard["allowed"]:
            return {
                "question": question,
                "keywords": keywords,
                "graph_results": graph_results,
                "vector_results": vector_results,
                "citations": citations,
                "answer": guard["message"],
                "guardrail": guard,
            }

        prompt = self.prompt_builder.build_prompt(
            question=question,
            graph_results=graph_results,
            vector_results=vector_results,
            language=language,
        )

        answer = self.answer_generator.generate(prompt)

        return {
            "question": question,
            "keywords": keywords,
            "graph_results": graph_results,
            "vector_results": vector_results,
            "citations": citations,
            "answer": answer,
            "guardrail": guard,
        }

    def close(self):
        self.retriever.close()


if __name__ == "__main__":
    pipeline = KGRAGPipeline()

    questions = [
        "How do I apply for myGAP?",
        "What is the fee for myGAP?",
        "Who is eligible for PA examination?",
        "Who should I contact for PA examination?",
        "What are the regulations for PA?",
        "Who won yesterday football match?",
    ]

    try:
        for question in questions:
            result = pipeline.ask(question)

            print("\n" + "=" * 80)
            print("QUESTION:", result["question"])
            print("KEYWORDS:", result["keywords"])
            print("GUARDRAIL:", result["guardrail"])

            print("\nGRAPH RESULTS")
            for item in result["graph_results"]:
                print(
                    f"- {item.get('main_topic_en')} -> "
                    f"{item.get('section_en')} "
                    f"(Score: {item.get('retrieval_score')})"
                )

            print("\nVECTOR RESULTS")
            for item in result["vector_results"]:
                metadata = item.get("metadata", {})
                print(
                    f"- {metadata.get('doc_id')} | "
                    f"{metadata.get('source_file')} | "
                    f"Score: {round(item.get('score', 0), 4)}"
                )

            print("\nCITATIONS")
            for cite in result["citations"]:
                print(
                    f"- {cite.get('citation_id')}: "
                    f"{cite.get('source_file')} "
                    f"(Score: {cite.get('score')})"
                )

            print("\nANSWER")
            print(result["answer"])

    finally:
        pipeline.close()
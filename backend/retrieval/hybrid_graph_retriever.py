from backend.rag.query_rewriter import QueryRewriter
from backend.graph.graph_query import GraphQuery


class HybridGraphRetriever:
    def __init__(self, top_k: int = 6):
        self.rewriter = QueryRewriter()
        self.graph = GraphQuery()
        self.top_k = top_k

        self.intent_section_map = {
            "application": ["how to apply", "application", "examination application"],
            "apply": ["how to apply", "application"],
            "register": ["how to apply", "application"],
            "fee": ["fee", "service fee", "fee rate"],
            "cost": ["fee", "service fee", "fee rate"],
            "price": ["fee", "service fee", "fee rate"],
            "eligibility": ["eligibility", "candidate eligibility"],
            "eligible": ["eligibility", "candidate eligibility"],
            "qualification": ["eligibility", "candidate eligibility"],
            "benefits": ["benefits"],
            "benefit": ["benefits"],
            "regulations": ["regulations"],
            "regulation": ["regulations"],
            "rules": ["regulations"],
            "law": ["regulations"],
            "contact officer": ["contact officer"],
            "contact": ["contact officer"],
            "officer": ["contact officer"],
            "certification": ["certification process", "certificate validity"],
            "process": ["certification process"],
        }

    def score_item(self, item: dict, keywords: list[str]) -> int:
        score = 0

        section = (item.get("section_en") or "").lower()
        main = (item.get("main_topic_en") or "").lower()
        node_type = str(item.get("section_type") or "").lower()

        for keyword in keywords:
            kw = keyword.lower()

            if kw in main:
                score += 5

            if kw in section:
                score += 12

            if kw in node_type:
                score += 10

            mapped_sections = self.intent_section_map.get(kw, [])

            for mapped in mapped_sections:
                if mapped in section:
                    score += 25

                if mapped in node_type:
                    score += 12

        important_types = {
            "fee": 4,
            "eligibility": 4,
            "application": 4,
            "regulation": 4,
            "certificationscheme": 2,
            "section": 1,
        }

        for t, weight in important_types.items():
            if t in node_type:
                score += weight

        return score

    def retrieve(self, question: str):
        rewritten = self.rewriter.rewrite(question)
        keywords = rewritten["graph_keywords"]

        all_results = []

        for keyword in keywords:
            sections = self.graph.get_sections(keyword)
            all_results.extend(sections)

        unique = {}

        for item in all_results:
            key = (
                item.get("main_topic_en"),
                item.get("section_en"),
            )
            unique[key] = item

        ranked = []

        for item in unique.values():
            score = self.score_item(item, keywords)

            ranked.append({
                **item,
                "retrieval_score": score,
            })

        ranked.sort(
            key=lambda x: x["retrieval_score"],
            reverse=True
        )

        return {
            "question": question,
            "keywords": keywords,
            "retrieved_context": ranked[: self.top_k],
        }

    def close(self):
        self.graph.close()


if __name__ == "__main__":
    retriever = HybridGraphRetriever(top_k=5)

    questions = [
        "How do I apply for myGAP?",
        "What is the fee for myGAP?",
        "Who is eligible for PA examination?",
        "Who should I contact for PA examination?",
        "What are the regulations for PA?",
    ]

    try:
        for question in questions:
            result = retriever.retrieve(question)

            print("\n" + "=" * 70)
            print("QUESTION:", result["question"])
            print("KEYWORDS:", result["keywords"])

            for item in result["retrieved_context"]:
                print(
                    f"- Score {item['retrieval_score']} | "
                    f"{item['main_topic_en']} → {item['section_en']} "
                    f"| Type: {item['section_type']}"
                )

    finally:
        retriever.close()
import re


class QueryRewriter:
    def rewrite(self, question: str):
        original = question
        query = question.lower()

        synonyms = {
            "apply": "application",
            "register": "application",
            "registration": "application",
            "application": "application",

            "fee": "fee",
            "cost": "fee",
            "price": "fee",

            "eligibility": "eligibility",
            "eligible": "eligibility",
            "qualification": "eligibility",

            "benefit": "benefits",
            "benefits": "benefits",
            "advantages": "benefits",

            "process": "process",
            "steps": "process",

            "certificate": "certification",
            "certification": "certification",

            "regulation": "regulations",
            "regulations": "regulations",
            "rules": "regulations",
            "rule": "regulations",
            "law": "regulations",
            "legal": "regulations",

            "contact": "contact officer",
            "officer": "contact officer",
        }

        keywords = []

        if "mygap" in query:
            keywords.append("myGAP")

        if re.search(r"\bpa\b", query) or re.search(r"\bapa\b", query):
            keywords.append("PA")

        for word, replacement in synonyms.items():
            if re.search(rf"\b{word}\b", query):
                keywords.append(replacement)

        if not keywords:
            keywords.append(question)

        return {
            "original_question": original,
            "graph_keywords": list(dict.fromkeys(keywords))
        }


if __name__ == "__main__":
    rewriter = QueryRewriter()

    tests = [
        "How do I apply for myGAP?",
        "What is the fee for myGAP?",
        "Who is eligible for PA examination?",
        "What are the regulations for PA?",
        "Who should I contact for PA examination?"
    ]

    for question in tests:
        result = rewriter.rewrite(question)
        print("=" * 60)
        print("Question :", result["original_question"])
        print("Keywords :", result["graph_keywords"])
class RAGGuardrails:
    AGRI_KEYWORDS = [
        "agriculture", "farmer", "crop", "soil", "doa", "mygap",
        "pa", "apa", "pesticide", "certification", "scheme",
        "fee", "eligibility", "application", "regulation"
    ]

    def is_agriculture_related(self, question: str) -> bool:
        q = question.lower()
        return any(word in q for word in self.AGRI_KEYWORDS)

    def has_context(self, graph_results: list[dict]) -> bool:
        return len(graph_results) > 0

    def validate(self, question: str, graph_results: list[dict]) -> dict:
        if not self.is_agriculture_related(question):
            return {
                "allowed": False,
                "message": "I can only answer agriculture-related questions from the knowledge graph."
            }

        if not self.has_context(graph_results):
            return {
                "allowed": False,
                "message": "I don't have enough information in the knowledge graph."
            }

        return {
            "allowed": True,
            "message": "Allowed"
        }
class CitationBuilder:
    def build(self, vector_results: list[dict]) -> list[dict]:
        citations = []

        for index, item in enumerate(vector_results, start=1):
            metadata = item.get("metadata", {})

            citations.append({
                "citation_id": f"Source {index}",
                "doc_id": metadata.get("doc_id"),
                "source_file": metadata.get("source_file"),
                "score": round(item.get("score", 0), 4),
                "preview": metadata.get("text", "")[:250].replace("\n", " ")
            })

        return citations
class PromptBuilder:

    def build_prompt(
        self,
        question: str,
        graph_results: list,
        vector_results: list,
        language: str = "English"
    ):
        graph_context = ""

        for item in graph_results:
            graph_context += f"""
Main Topic: {item.get('main_topic_en')}
Section: {item.get('section_en')}
Type: {item.get('section_type')}
Score: {item.get('retrieval_score')}
"""

        document_context = ""

        for doc in vector_results:
            metadata = doc.get("metadata", {})
            document_context += f"""
Document: {metadata.get('doc_id')}
Title: {metadata.get('title')}
Source: {metadata.get('source_file')}
Content:
{metadata.get('text', '')[:3500]}
"""

        return f"""
You are AgriAssist Malaysia, an agriculture knowledge assistant.

Answer using ONLY the graph and document context below.

Rules:
1. If exact details are available, answer directly.
2. If only a related section is available, say which section was found and explain that exact details are limited.
3. Do not invent amounts, dates, names, or procedures.
4. Do not say "I couldn't find enough information" if a relevant graph section or document exists.
5. Answer in {language}.

User Question:
{question}

Graph Context:
{graph_context}

Document Context:
{document_context}

Final Answer:
""".strip()
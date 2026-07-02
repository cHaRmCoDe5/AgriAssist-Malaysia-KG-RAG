import os
import sys

# ---------------------------------------------------------
# Allow frontend to import backend
# ---------------------------------------------------------
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

sys.path.append(ROOT_DIR)

from backend.rag.pipeline import KGRAGPipeline


# ---------------------------------------------------------
# Create ONE pipeline instance
# ---------------------------------------------------------
pipeline = KGRAGPipeline()


# ---------------------------------------------------------
# Ask AgriAssist
# ---------------------------------------------------------
def ask_agriassist(question, language="English"):

    try:

        result = pipeline.ask(
            question=question,
            language=language
        )

        return result

    except Exception as e:

        return {

            "answer": f"❌ Error: {str(e)}",

            "graph_results": [],

            "vector_results": [],

            "keywords": []

        }


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------
if __name__ == "__main__":

    response = ask_agriassist(

        "How do I apply for myGAP?"

    )

    print("=" * 60)

    print(response["answer"])
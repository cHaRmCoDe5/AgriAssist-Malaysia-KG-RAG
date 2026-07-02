import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


class Embedder:

    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

        self.model = "text-embedding-3-small"

    def embed_text(self, text: str):

        response = self.client.embeddings.create(
            model=self.model,
            input=text
        )

        return response.data[0].embedding

    def embed_texts(self, texts):

        embeddings = []

        for text in texts:
            vector = self.embed_text(text)
            embeddings.append(vector)

        return embeddings


if __name__ == "__main__":

    embedder = Embedder()

    vector = embedder.embed_text(
        "How do I apply for myGAP?"
    )

    print("=" * 60)
    print("Embedding generated successfully")
    print("Vector length:", len(vector))
    print("First 10 values:")
    print(vector[:10])
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


class AnswerGenerator:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def generate(self, prompt: str):

        response = self.client.chat.completions.create(

            model="gpt-4o-mini",

            temperature=0.2,

            messages=[
                {
                    "role": "system",
                    "content": "You are an expert agriculture assistant. Answer ONLY using the provided graph context. Never make up information."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content


if __name__ == "__main__":

    prompt = """
You are a helpful agriculture assistant.

Question:
How do I apply for myGAP?

Graph Context

How to Apply

Benefits

Service Fee

Certification Process
"""

    generator = AnswerGenerator()

    answer = generator.generate(prompt)

    print("=" * 60)
    print(answer)

import requests


class LLMService:

    def __init__(self, model="llama3"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def generate_answer(self, question, context):

        prompt = f"""
        Answer the question using only the
        provided document context.

        Context:
        {context}

        Question:
        {question}

        If the answer is not in the context,
        say that the information is not available.
        """

        response = requests.post(
            self.url,
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        return response.json()["response"]
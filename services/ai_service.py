import os
from ollama import Client


class AIService:
    def __init__(self):
        self.client = Client(
            host=os.getenv(
                "OLLAMA_HOST",
                "http://localhost:11434",
            )
        )
        self.model = os.getenv(
            "OLLAMA_MODEL",
            "llama3.2:1b",
        )

    def summarize(self, text: str) -> str:
        response = self.client.chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Summarize the supplied text clearly "
                        "and concisely. Preserve key facts."
                    ),
                },
                {
                    "role": "user",
                    "content": text,
                },
            ],
        )

        return response.message.content
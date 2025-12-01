from app.core.model_client import get_genai_client

class EmailRepository:
    def __init__(self):
        self.client = get_genai_client()

    async def call_model(self, prompt: str):
        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text

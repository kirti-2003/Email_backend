from core.model_client import get_gemma_model

class EmailRepository:
    def __init__(self):
        self.model = get_gemma_model()

    async def call_model(self, prompt: str) -> str:
        response = self.model.generate_content(
            prompt,
            generation_config={
                "max_output_tokens": 500,
                "temperature": 0.5,
                "top_p": 0.9
            }
        )
        return response.text

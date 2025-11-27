from repositories.email_repository import EmailRepository
from utils.prompt_builder import build_email_prompt

class EmailService:
    def __init__(self):
        self.repo = EmailRepository()

    async def generate_email(self, subject, message, tone):
        prompt = build_email_prompt(subject, message, tone)
        return await self.repo.call_model(prompt)

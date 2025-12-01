from app.repositories.email_repository import EmailRepository
from app.utils.prompt_builder import build_email_prompt, build_rewrite_prompt, build_subject_prompt


class EmailService:
    def __init__(self):
        self.repo = EmailRepository()

    async def generate_email(self, subject, message, tone):
        prompt = build_email_prompt(subject, message, tone)
        return await self.repo.call_model(prompt)
    
    async def rewrite_email(self, text: str, tone: str):
        prompt = build_rewrite_prompt(text, tone)
        return await self.repo.call_model(prompt)
    
    async def generate_subject(self, message, tone):
        prompt = build_subject_prompt(message, tone)
        return await self.repo.call_model(prompt)

from fastapi import APIRouter
from models.schemas.email_schema import EmailRequest
from services.email_service import EmailService

router = APIRouter(prefix="/email", tags=["Email"])
service = EmailService()

@router.post("/generate")
async def generate_email(req: EmailRequest):
    result = await service.generate_email(
        req.subject, req.message, req.tone
    )
    return {"email": result}

from fastapi import APIRouter
from app.models.schemas.email_schema import EmailRequest,RewriteRequest,SubjectRequest
from app.services.email_service import EmailService

router = APIRouter(prefix="/email", tags=["Email"])
service = EmailService()

@router.post("/generate")
async def generate_email(req: EmailRequest):
    result = await service.generate_email(
        req.subject, req.message, req.tone
    )
    return {"email": result}

@router.post("/rewrite")
async def rewrite_email(req: RewriteRequest):
    result = await service.rewrite_email(req.text, req.tone)
    return {"rewritten_email": result}


@router.post("/subject")
async def generate_subject(req: SubjectRequest):
    result = await service.generate_subject(req.message, req.tone)
    return {"subject": result}

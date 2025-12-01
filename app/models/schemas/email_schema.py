from pydantic import BaseModel

class EmailRequest(BaseModel):
    subject: str
    message: str
    tone: str = "professional"


class RewriteRequest(BaseModel):
    text: str
    tone: str = "professional"
    

class SubjectRequest(BaseModel):
    message: str
    tone: str = "professional"


def build_email_prompt(subject: str, message: str, tone: str) -> str:
    return f"""
You are an expert email writer. Write a polished, clear, professional email.

Subject: {subject}
Message Details: {message}
Tone: {tone}

Requirements:
- Keep it natural and human-like
- Avoid robotic or repetitive language
- Maintain consistent tone
- Produce a clean email body (no disclaimers)

Generate only the email content.
"""

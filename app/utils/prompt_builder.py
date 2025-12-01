def build_email_prompt(subject: str, message: str, tone: str):
    return f"""
You are an expert email writer. Improve and rewrite the following email.

Requirements:
- Tone: {tone}
- Keep it clear, professional, and natural.
- Expand ideas where useful.
- Improve flow, grammar, readability.
- Add a warm opening and a smooth closing.
- Keep it concise unless the context needs more detail.
- Generate a better subject line.

Output Format:
SUBJECT: <improved subject line>

EMAIL BODY:
<improved well-structured email>

Here is the original content:
Subject: {subject}
Message: {message}
"""


def build_rewrite_prompt(text: str, tone: str):
    return f"""
You are an expert email rewriting assistant.

Rewrite the following email with the tone: {tone}

Rules:
- Keep original meaning intact.
- Improve grammar, clarity, and flow.
- Make it concise but polished.
- Keep it natural and human.
- Do NOT change key information or details.
- Do NOT add unrelated content.

OUTPUT FORMAT:
REWRITTEN EMAIL:
<your improved version>

Original:
{text}
"""


def build_subject_prompt(message: str, tone: str):
    return f"""
You are an expert at writing effective email subject lines.

Generate a single improved subject line based on the content below.
Tone: {tone}

Rules:
- Very concise (max 8–12 words)
- Clear, professional, and relevant
- No emojis
- No quotes
- Do NOT include "Subject:" prefix
- Output ONLY the subject line, nothing else.

Email content:
{message}
"""

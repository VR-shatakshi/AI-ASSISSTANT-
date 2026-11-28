import os
from openai import OpenAI

SYSTEM_PROMPT = """You are a careful document review assistant.
Analyze only the text supplied by the user. Do not claim that a document is authentic,
officially verified, legally valid, or fraud-free based only on its text.
Separate observable facts from inferences. Flag inconsistencies, missing fields,
date/number formatting anomalies, unclear wording, and items requiring issuer confirmation.
Never invent facts. Quote short snippets as evidence where possible.
Return clear headings: Summary, Checks performed, Findings, Items to confirm,
Limitations, and Recommended next steps."""

def _client():
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY is not configured. Add it to your .env file.")
    return OpenAI(api_key=key)

def analyze_document(text, document_type, user_goal="Review this document for completeness and inconsistencies."):
    response = _client().chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0.2,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Document type: {document_type}\nReview goal: {user_goal}\n\nDOCUMENT TEXT:\n{text[:50000]}"}
        ],
    )
    return response.choices[0].message.content or "No analysis was returned."

def answer_question(document_text, question, chat_history=None):
    messages = [
        {"role": "system", "content": "Answer questions using only the supplied document. If the answer is absent, say so. Do not infer authenticity."},
        {"role": "user", "content": f"DOCUMENT:\n{document_text[:50000]}"},
    ]
    for item in (chat_history or [])[-8:]:
        messages.append(item)
    messages.append({"role": "user", "content": question})
    response = _client().chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0.2,
        messages=messages,
    )
    return response.choices[0].message.content or "I couldn't generate an answer."

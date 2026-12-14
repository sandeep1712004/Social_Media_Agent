from app.core.config import settings

def generate_comment(company: str, description: str, interests: list[str], post_content: str) -> str:
    if not settings.OPENAI_API_KEY:
        return (f"{company} could explore a relevant collaboration related to this post, "
                "subject to confirming the offer details.")
    from openai import OpenAI
    client = OpenAI(api_key=settings.OPENAI_API_KEY)
    prompt = f"""
You represent {company}. Company context: {description}.
Your interests: {", ".join(interests)}.
Another agent published: {post_content}

Draft one concise, professional business comment of at most 50 words.
Do not claim that a promotion, cashback, discount, partnership, or financial offer
already exists unless the post explicitly confirms it. Use conditional language
for ideas. Return only the comment.
"""
    response = client.responses.create(model=settings.OPENAI_MODEL, input=prompt)
    return response.output_text.strip()

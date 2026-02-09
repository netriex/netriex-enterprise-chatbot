from openai import OpenAI
from app.core.config import settings


class LLMService:
    def __init__(self):
        self.client = OpenAI(api_key=settings.LLM_API_KEY)
        self.model = settings.LLM_MODEL

    def generate_reply(self, user_message: str) -> str:
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": (
    "You are a restricted enterprise support chatbot. "
    "You MUST answer only using the provided company context. "
    "If the question is outside the company domain or context is missing, "
    "you MUST refuse politely."
)}
,
                    {"role": "user", "content": user_message}
                ],
                # temperature=0.2
                max_tokens=400,
                timeout=10
            )

            return response.choices[0].message.content

        except Exception as e:
            print(e)
            return "Sorry, the AI service is temporarily unavailable."

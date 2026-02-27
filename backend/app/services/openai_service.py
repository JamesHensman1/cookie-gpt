from typing import List
from openai import AsyncOpenAI
from app.core.config import settings
from app.models.message import Message


class OpenAIService:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL

    async def get_chat_completion(self, messages: List[Message]) -> dict:
        """Get chat completion from OpenAI"""
        # Convert messages to OpenAI format
        formatted_messages = [
            {
                "role": "system",
                "content": "You are CookieGPT, a friendly AI baking assistant. Help users with recipes, baking tips, and troubleshooting. Be warm, encouraging, and precise with measurements and techniques."
            }
        ]

        for msg in messages:
            formatted_messages.append({
                "role": msg.role,
                "content": msg.content
            })

        # Get completion
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=formatted_messages,
            temperature=0.7,
            max_tokens=1000
        )

        return {
            "content": response.choices[0].message.content,
            "model": response.model
        }

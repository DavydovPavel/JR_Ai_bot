import logging
from openai import AsyncOpenAI
from my_bot.schemas.quiz import QuizQuestion, QuizCheckResult

logger = logging.getLogger(__name__)

class OpenAIService:
    def __init__(self, api_key: str, model: str):
        self.client = AsyncOpenAI(api_key=api_key, base_url="https://openrouter.ai/api/v1")
        self.model = model

    async def text(self, prompt: str) -> str:
        response = await self.client.responses.create(
            model=self.model,
            input=[{"role": "user", "content": [{"type": "input_text", "text": prompt}]}],
        )
        return response.output_text.strip()

    async def text_with_image(self, prompt: str, image_path: str) -> str:
        with open(image_path, "rb") as f:
            image_bytes = f.read()

        response = await self.client.responses.create(
            model=self.model,
            input=[{
                "role": "user",
                "content": [
                    {"type": "input_text", "text": prompt},
                    {"type": "input_image", "image_bytes": image_bytes},
                ],
            }],
        )
        return response.output_text.strip()

    async def quiz_question(self, prompt: str) -> QuizQuestion:
        response = await self.client.responses.parse(
            model=self.model,
            input=[{"role": "user", "content": prompt}],
            text_format=QuizQuestion,
        )
        return response.output_parsed

    async def quiz_check(self, prompt: str) -> QuizCheckResult:
        response = await self.client.responses.parse(
            model=self.model,
            input=[{"role": "user", "content": prompt}],
            text_format=QuizCheckResult,
        )
        return response.output_parsed
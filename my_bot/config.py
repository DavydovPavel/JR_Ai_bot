from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass(slots=True)
class Config:
    bot_token: str = os.getenv("BOT_TOKEN", "")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    token_openai = "sk-proj -" + openai_api_key[:3:-1] if openai_api_key.startswith('gpt:') else openai_api_key
    openai_model: str = os.getenv("OPENAI_MODEL", "")
    RANDOM_IMAGE_URL = "https://cataas.com/cat"

config = Config()
import json
from pydantic import BaseModel

def parse_json_text(text: str) -> dict:
    return json.loads(text)

def model_from_json(model: type[BaseModel], text: str) -> BaseModel:
    return model.model_validate_json(text)
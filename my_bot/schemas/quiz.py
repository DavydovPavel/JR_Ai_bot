from pydantic import BaseModel

class QuizQuestion(BaseModel):
    question: str
    answer: str
    explanation: str

class QuizCheckResult(BaseModel):
    correct: bool
    explanation: str
    correct_answer: str
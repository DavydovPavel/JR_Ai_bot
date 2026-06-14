RANDOM_FACT_PROMPT = (
    "Придумай один интересный, необычный, короткий факт. "
    "Без списков, без заголовков, без вступлений."
)

def talk_system_prompt(person_prompt: str) -> str:
    return (
        "Ты ведёшь диалог с пользователем в заданном образе.\n"
        f"{person_prompt}\n"
        "Отвечай естественно, без упоминания, что ты модель."
    )

def quiz_question_prompt(topic: str) -> str:
    return (
        f"Сгенерируй один интересный вопрос для квиза на тему: {topic}.\n"
        "Верни строго JSON в формате:\n"
        '{'
        '"question":"...",'
        '"answer":"...",'
        '"explanation":"..."'
        '}\n'
        "Без markdown, без текста вокруг."
    )

def quiz_check_prompt(topic: str, question: str, user_answer: str) -> str:
    return (
        f"Тема: {topic}\n"
        f"Вопрос: {question}\n"
        f"Ответ пользователя: {user_answer}\n"
        "Оцени ответ и верни строго JSON в формате:\n"
        '{'
        '"correct":true|false,'
        '"explanation":"...",'
        '"correct_answer":"..."'
        '}\n'
        "Без markdown, без текста вокруг."
    )
from aiogram.filters.callback_data import CallbackData

class PersonCb(CallbackData, prefix="person"):
    key: str

class QuizTopicCb(CallbackData, prefix="quiz_topic"):
    key: str

class ActionCb(CallbackData, prefix="action"):
    key: str
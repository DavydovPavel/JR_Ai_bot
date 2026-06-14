from aiogram.fsm.state import State, StatesGroup

class TalkStates(StatesGroup):
    choosing_person = State()
    chatting = State()

class QuizStates(StatesGroup):
    choosing_topic = State()
    waiting_answer = State()

class GptStates(StatesGroup):
    chatting = State()
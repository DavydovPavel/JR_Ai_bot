from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup

def finish_keyboard() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Закончить", callback_data="start")
    return kb.as_markup()

def random_keyboard() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Закончить", callback_data="start")
    kb.button(text="Хочу ещё факт", callback_data="random")
    kb.adjust(1, 1)
    return kb.as_markup()

def talk_person_keyboard() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Илон Маск", callback_data="person:elon")
    kb.button(text="Шерлок Холмс", callback_data="person:holmes")
    kb.button(text="Пушкин", callback_data="person:pushkin")
    kb.button(text="Закончить", callback_data="start")
    kb.adjust(2, 1)
    return kb.as_markup()

def quiz_topic_keyboard() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Python", callback_data="quiz_topic:python")
    kb.button(text="История", callback_data="quiz_topic:history")
    kb.button(text="Космос", callback_data="quiz_topic:space")
    kb.button(text="Закончить", callback_data="start")
    kb.adjust(2, 1)
    return kb.as_markup()

def quiz_controls_keyboard() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Ещё вопрос на эту тему", callback_data="quiz_more")
    kb.button(text="Сменить тему", callback_data="quiz_change_topic")
    kb.button(text="Закончить", callback_data="start")
    kb.adjust(1, 1, 1)
    return kb.as_markup()
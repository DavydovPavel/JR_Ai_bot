import logging
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, ContentType
from aiogram.fsm.context import FSMContext

logger = logging.getLogger(__name__)
router = Router()

START_TEXT = (
    "Привет! Я умею:\n"
    "/random — случайный факт\n"
    "/gpt — ChatGPT интерфейс\n"
    "/talk — диалог с известной личностью\n"
    "/quiz — квиз"
)

@router.message(F.text == "/start")
async def start_cmd(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(START_TEXT)

@router.callback_query(F.data == "start")
async def start_cb(callback: CallbackQuery, state: FSMContext):
    await state.clear()

    if callback.message.content_type == ContentType.TEXT:
        await callback.message.edit_text(START_TEXT)
    else:
        await callback.message.edit_caption(caption=START_TEXT)

    await callback.answer()
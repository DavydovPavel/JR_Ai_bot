import logging
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.fsm.context import FSMContext
from my_bot.keyboards.inline import random_keyboard
from my_bot.texts.prompts import RANDOM_FACT_PROMPT
from my_bot.services.openai_service import OpenAIService
from my_bot.utils.paths import asset_path

logger = logging.getLogger(__name__)
router = Router()

@router.message(F.text == "/random")
async def random_cmd(message: Message, state: FSMContext, openai_service: OpenAIService):
    await state.clear()
    text = await openai_service.text(RANDOM_FACT_PROMPT)
    await message.answer_photo(photo=FSInputFile(asset_path("random.jpg")), caption=text, reply_markup=random_keyboard())

@router.callback_query(F.data == "random")
async def random_cb(callback: CallbackQuery, state: FSMContext, openai_service: OpenAIService):
    await state.clear()
    text = await openai_service.text(RANDOM_FACT_PROMPT)
    await callback.message.answer(text, reply_markup=random_keyboard())
    await callback.answer()
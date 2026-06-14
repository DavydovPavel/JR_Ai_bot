import logging
from aiogram import Router, F
from aiogram.types import Message, FSInputFile, CallbackQuery
from aiogram.fsm.context import FSMContext
from my_bot.states import GptStates
from my_bot.keyboards.inline import finish_keyboard
from my_bot.services.openai_service import OpenAIService
from my_bot.utils.paths import asset_path

logger = logging.getLogger(__name__)
router = Router()

@router.message(F.text == "/gpt")
async def gpt_cmd(message: Message, state: FSMContext):
    await state.set_state(GptStates.chatting)
    await message.answer_photo(
        photo=FSInputFile(asset_path("gpt.jpg")),
        caption="Отправь текст, и я передам его в ChatGPT."
    )

@router.message(GptStates.chatting, F.text)
async def gpt_text(message: Message, state: FSMContext, openai_service: OpenAIService):
    answer = await openai_service.text(message.text)
    await message.answer(answer, reply_markup=finish_keyboard())
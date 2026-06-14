import logging, time
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.fsm.context import FSMContext
from my_bot.states import TalkStates
from my_bot.callback_data import PersonCb
from my_bot.keyboards.inline import talk_person_keyboard, finish_keyboard
from my_bot.texts.persons import PERSON_PROMPTS
from my_bot.texts.prompts import talk_system_prompt
from my_bot.services.openai_service import OpenAIService

logger = logging.getLogger(__name__)
router = Router()
IMAGE = f"https://cataas.com/cat?ts={time.time()}"

@router.message(F.text == "/talk")
async def talk_cmd(message: Message, state: FSMContext):
    await state.set_state(TalkStates.choosing_person)
    await message.answer_photo(photo=IMAGE, caption="Выберите известную личность:", reply_markup=talk_person_keyboard())

@router.callback_query(PersonCb.filter())
async def talk_choose(callback: CallbackQuery, callback_data: PersonCb, state: FSMContext):
    await state.set_state(TalkStates.chatting)
    await state.update_data(person=callback_data.key, mode="talk")
    await callback.message.answer("Личность выбрана. Теперь пишите сообщение.")
    await callback.answer()

@router.message(TalkStates.chatting, F.text)
async def talk_chat(message: Message, state: FSMContext, openai_service: OpenAIService):
    data = await state.get_data()
    person_key = data.get("person", "holmes")
    system_prompt = talk_system_prompt(PERSON_PROMPTS.get(person_key, PERSON_PROMPTS["holmes"]))
    answer = await openai_service.text(
        f"{system_prompt}\n\nСообщение пользователя: {message.text}"
    )
    await message.answer(answer, reply_markup=finish_keyboard())
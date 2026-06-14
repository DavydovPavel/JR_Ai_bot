import logging
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.fsm.context import FSMContext
from my_bot.states import QuizStates
from my_bot.callback_data import QuizTopicCb
from my_bot.keyboards.inline import quiz_topic_keyboard, quiz_controls_keyboard
from my_bot.texts.prompts import quiz_question_prompt, quiz_check_prompt
from my_bot.texts.quiz_names import QUIZ_TOPICS
from my_bot.services.openai_service import OpenAIService
from my_bot.utils.paths import asset_path

logger = logging.getLogger(__name__)
router = Router()

@router.message(F.text == "/quiz")
async def quiz_cmd(message: Message, state: FSMContext):
    await state.set_state(QuizStates.choosing_topic)
    await message.answer_photo(
        photo=FSInputFile(asset_path("quiz.jpg")),
        caption="Выберите тему квиза:",
        reply_markup=quiz_topic_keyboard()
    )

@router.callback_query(QuizTopicCb.filter())
async def quiz_choose_topic(
    callback: CallbackQuery,
    callback_data: QuizTopicCb,
    state: FSMContext,
    openai_service: OpenAIService
):
    topic = QUIZ_TOPICS[callback_data.key]
    question = await openai_service.quiz_question(quiz_question_prompt(topic))

    await state.update_data(
        mode="quiz",
        topic=topic,
        last_question=question.question,
        correct_answer=question.answer,
        score=0,
        total=0,
    )
    await state.set_state(QuizStates.waiting_answer)
    await callback.message.answer(question.question)
    await callback.answer()

@router.message(QuizStates.waiting_answer, F.text)
async def quiz_answer(
    message: Message,
    state: FSMContext,
    openai_service: OpenAIService
):
    data = await state.get_data()
    topic = data["topic"]
    question = data["last_question"]
    score = int(data.get("score", 0))
    total = int(data.get("total", 0)) + 1

    result = await openai_service.quiz_check(
        quiz_check_prompt(topic, question, message.text)
    )

    if result.correct:
        score += 1

    await state.update_data(score=score, total=total)

    text = (
        f"{'✅ Верно' if result.correct else '❌ Неверно'}\n"
        f"{result.explanation}\n"
        f"Правильный ответ: {result.correct_answer}\n\n"
        f"Счёт: {score}/{total}"
    )
    await message.answer(text, reply_markup=quiz_controls_keyboard())

@router.callback_query(F.data == "quiz_more")
async def quiz_more(
    callback: CallbackQuery,
    state: FSMContext,
    openai_service: OpenAIService
):
    data = await state.get_data()
    topic = data.get("topic")
    if not topic:
        await callback.answer()
        return

    question = await openai_service.quiz_question(quiz_question_prompt(topic))
    await state.update_data(
        last_question=question.question,
        correct_answer=question.answer
    )
    await state.set_state(QuizStates.waiting_answer)
    await callback.message.answer(question.question)
    await callback.answer()

@router.callback_query(F.data == "quiz_change_topic")
async def quiz_change_topic(
    callback: CallbackQuery,
    state: FSMContext
):
    await state.set_state(QuizStates.choosing_topic)
    await callback.message.answer(
        "Выберите новую тему:",
        reply_markup=quiz_topic_keyboard()
    )
    await callback.answer()
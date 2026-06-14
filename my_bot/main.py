import asyncio, logging, sys

from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand, MenuButtonCommands

from my_bot.config import config
from my_bot.handlers import start, random_fact, gpt, talk, quiz
from my_bot.services.openai_service import OpenAIService


async def setup_bot(bot: Bot) -> None:
    await bot.set_my_commands([
        BotCommand(command="start", description="Главное меню"),
        BotCommand(command="random", description="Случайный факт"),
        BotCommand(command="gpt", description="ChatGPT интерфейс"),
        BotCommand(command="talk", description="Диалог с личностью"),
        BotCommand(command="quiz", description="Квиз"),
    ])

    await bot.set_chat_menu_button(
        menu_button=MenuButtonCommands()
    )


async def main():
    bot = Bot(token=config.bot_token)
    dp = Dispatcher()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        stream=sys.stdout,
    )

    dp["openai_service"] = OpenAIService(
        api_key=config.openai_api_key,
        model=config.openai_model,
    )

    dp.include_router(start.router)
    dp.include_router(random_fact.router)
    dp.include_router(gpt.router)
    dp.include_router(talk.router)
    dp.include_router(quiz.router)

    await setup_bot(bot)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

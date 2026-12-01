import asyncio
import logging
from aiogram import Bot, Dispatcher

from src.config import load_config
from src.currency_api import CurrencyClient
from src.handlers import create_router

async def main() -> None:
    logging.basicConfig(level=logging.INFO)
    config = load_config()

    bot = Bot(token=config.bot_token)
    dp = Dispatcher()

    currency_client = CurrencyClient(
        api_url=config.nbu_api_url,
        cache_ttl_seconds=config.cache_ttl_seconds,
    )
    dp.include_router(create_router(currency_client))

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

    ##main
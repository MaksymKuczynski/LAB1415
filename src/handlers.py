import re
from typing import Optional
from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

from src.currency_api import CurrencyClient
from src.converter import convert_currency

POPULAR_CURRENCIES = ["USD", "EUR", "PLN", "GBP"]
CONVERT_PATTERN = re.compile(
    r"^\s*(\d+(?:[.,]\d+)?)\s+([a-zA-Z]{3})\s+(?:to|в|у|на|-|—)?\s*([a-zA-Z]{3})\s*$",
    re.IGNORECASE,
)


def create_router(client: Optional[CurrencyClient] = None) -> Router:
    router = Router()
    currency_client = client or CurrencyClient()

    @router.message(CommandStart())
    async def cmd_start(message: Message) -> None:
        await message.answer(
            "Привіт! Я бот для конвертації валют за курсом НБУ.\n\n"
            "Як користуватися:\n"
            "• Напиши конвертацію, наприклад: <code>100 USD to UAH</code> або <code>50 EUR UAH</code>\n"
            "• /rates — популярні курси валют\n"
            "• /help — довідка",
            parse_mode="HTML",
        )

    @router.message(Command("help"))
    async def cmd_help(message: Message) -> None:
        await message.answer(
            "Формат запиту: <code>&lt;сума&gt; &lt;валюта_з&gt; [to] &lt;валюта_в&gt;</code>\n"
            "Приклади:\n"
            "• <code>250 USD to UAH</code>\n"
            "• <code>1000 UAH to EUR</code>\n"
            "• <code>75.5 PLN to UAH</code>",
            parse_mode="HTML",
        )

    @router.message(Command("rates"))
    async def cmd_rates(message: Message) -> None:
        try:
            rates = await currency_client.get_rates()
        except Exception:
            await message.answer("Не вдалося отримати курси валют від НБУ. Спробуй пізніше.")
            return

        lines = ["<b>Актуальні курси до UAH (НБУ):</b>"]
        for code in POPULAR_CURRENCIES:
            if code in rates:
                lines.append(f"• 1 {code} = {rates[code]:.4f} UAH")

        await message.answer("\n".join(lines), parse_mode="HTML")

    @router.message(F.text)
    async def handle_conversion(message: Message) -> None:
        match = CONVERT_PATTERN.match(message.text or "")
        if not match:
            await message.answer(
                "Не розпізнав запит. Приклад: <code>100 USD to UAH</code> або використай /help.",
                parse_mode="HTML",
            )
            return

        raw_amount, from_curr, to_curr = match.groups()
        amount = float(raw_amount.replace(",", "."))

        try:
            rates = await currency_client.get_rates()
            converted = convert_currency(amount, from_curr, to_curr, rates)
        except KeyError:
            await message.answer("Перевір коди валют (наприклад: UAH, USD, EUR, PLN, GBP).")
        except ValueError as err:
            await message.answer(f"Помилка: {err}")
        except Exception:
            await message.answer("Сталася помилка під час отримання курсів. Спробуй ще раз.")
            return

        await message.answer(
            f"{amount:g} {from_curr.upper()} = <b>{converted:.2f} {to_curr.upper()}</b>",
            parse_mode="HTML",
        )

    return router
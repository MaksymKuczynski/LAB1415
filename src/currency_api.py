from typing import Dict
import aiohttp

NBU_EXCHANGE_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"

async def fetch_rates_to_uah() -> Dict[str, float]:
    rates: Dict[str, float] = {
        "UAH": 1.0
    }

    timeout = aiohttp.ClientTimeout(total=10)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        async with session.get(NBU_EXCHANGE_URL) as response:
            response.raise_for_status()
            data = await response.json()

    for item in data:
        code = item.get("cc")
        rate = item.get("rate")
        if code and isinstance(rate, (int, float)) and rate > 0:
            rates[code.upper()] = float(rate)

    return rates
import time
from typing import Dict, Optional
import aiohttp

NBU_EXCHANGE_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"


class CurrencyClient:
    """Клієнт для отримання курсів валют з API НБУ з простим кешем у пам'яті."""

    def __init__(
        self,
        api_url: str = NBU_EXCHANGE_URL,
        cache_ttl_seconds: int = 300,
        timeout_seconds: float = 10.0,
    ) -> None:
        self.api_url = api_url
        self.cache_ttl_seconds = cache_ttl_seconds
        self.timeout = aiohttp.ClientTimeout(total=timeout_seconds)
        self._cached_rates: Optional[Dict[str, float]] = None
        self._cached_at: float = 0.0

    async def get_rates(self) -> Dict[str, float]:
        """Повертає курси валют відносно UAH (з урахуванням TTL-кешу)."""
        now = time.monotonic()
        if self._cached_rates is not None and (now - self._cached_at) < self.cache_ttl_seconds:
            return dict(self._cached_rates)

        rates: Dict[str, float] = {"UAH": 1.0}

        async with aiohttp.ClientSession(timeout=self.timeout) as session:
            async with session.get(self.api_url) as response:
                response.raise_for_status()
                data = await response.json()

        for item in data:
            code = item.get("cc")
            rate = item.get("rate")
            if code and isinstance(rate, (int, float)) and rate > 0:
                rates[code.upper()] = float(rate)

        self._cached_rates = rates
        self._cached_at = now
        return dict(rates)


async def fetch_rates_to_uah() -> Dict[str, float]:
    """Сумісна функція-обгортка для отримання курсів до UAH."""
    client = CurrencyClient()
    return await client.get_rates()
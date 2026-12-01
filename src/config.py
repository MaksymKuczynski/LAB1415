import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Config:
    bot_token: str
    nbu_api_url: str = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
    cache_ttl_seconds: int = 3600


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise ValueError("BOT_TOKEN environment variable is not set")
    return Config(bot_token=token)

......
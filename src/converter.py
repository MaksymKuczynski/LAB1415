from typing import Dict


def convert_currency(amount: float, from_currency: str, to_currency: str, rates: Dict[str, float]) -> float:
    """Конвертує суму з from_currency у to_currency через курс до UAH."""
    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")

    src = from_currency.strip().upper()
    dst = to_currency.strip().upper()

    if src not in rates:
        raise KeyError(f"Невідома валюта: {src}")
    if dst not in rates:
        raise KeyError(f"Невідома валюта: {dst}")

    if src == dst:
        return round(float(amount), 2)

    amount_in_uah = amount * rates[src]
    result = amount_in_uah / rates[dst]
    return round(result, 2)
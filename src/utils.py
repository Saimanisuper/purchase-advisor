import re


def clean_text(text: str) -> str:
    if not text:
        return ""
    return text.strip().lower()


def normalize_price(price_input: str):
    if not price_input:
        return 0.0, "$"

    currency = "$"
    lower = price_input.lower()

    if "₹" in price_input or "rs" in lower or "inr" in lower:
        currency = "₹"
    elif "€" in price_input or "eur" in lower:
        currency = "€"
    elif "£" in price_input or "gbp" in lower:
        currency = "£"

    clean_price = re.sub(r"[^\d.]", "", price_input)
    try:
        return float(clean_price), currency
    except ValueError:
        return 0.0, currency

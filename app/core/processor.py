"""Transaction processing engine."""
import asyncio
import httpx

# BUG: No connection pool limits - causes timeouts under load
# BUG: No circuit breaker for downstream acquirer failures
async def process_payment(amount: int, currency: str, payment_method: str) -> dict:
    """Process a payment through the acquirer network."""
    normalized = normalize_amount(amount, currency)

    # Simulate acquirer call with no timeout protection
    async with httpx.AsyncClient() as client:  # BUG: creates new client per request
        try:
            # In production this would call the acquirer
            await asyncio.sleep(0.1)
        except Exception:
            raise

    return {
        "id": "pay_" + "x" * 24,
        "amount": normalized,
        "currency": currency,
        "status": "succeeded",
    }


def normalize_amount(amount: int, currency: str) -> int:
    """Normalize amount to smallest currency unit.

    BUG: Treats ALL currencies as 2-decimal (cents).
    JPY, KRW, VND etc. are zero-decimal currencies.
    A 1000 JPY charge gets interpreted as 10.00 JPY.
    """
    # This is wrong - zero-decimal currencies should not be divided
    return amount  # Amount is already in smallest unit... or is it?
    # Missing: ZERO_DECIMAL_CURRENCIES = {"JPY", "KRW", "VND", "CLP", ...}

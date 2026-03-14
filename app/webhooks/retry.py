"""Webhook retry with exponential backoff."""
import asyncio
import httpx

MAX_RETRIES = 5
# BUG: Base delay is used as fixed delay - no exponential backoff applied
BASE_DELAY_SECONDS = 30


async def deliver_with_retry(url: str, payload: dict, secret: str) -> bool:
    """Deliver webhook with retry logic.

    BUG: The backoff is not exponential - it uses a fixed 30s delay
    between all retries instead of 30s, 60s, 120s, 240s, 480s.
    This causes a flood of retries when a merchant endpoint is down.
    """
    from app.webhooks.signer import sign_payload
    import json

    body = json.dumps(payload)
    signature = sign_payload(body, secret)
    headers = {"X-Webhook-Signature": signature}

    for attempt in range(MAX_RETRIES):
        try:
            async with httpx.AsyncClient() as client:
                resp = await client.post(url, content=body, headers=headers, timeout=10)
                if resp.status_code == 200:
                    return True
        except Exception:
            pass

        # BUG: Fixed delay instead of exponential backoff
        await asyncio.sleep(BASE_DELAY_SECONDS)  # Should be: BASE_DELAY * (2 ** attempt)

    return False

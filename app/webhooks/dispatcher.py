"""Webhook event dispatcher."""
import asyncio
from datetime import datetime

_event_queue: list[dict] = []


async def dispatch_event(event_type: str, payload: dict, merchant_webhook_url: str):
    """Dispatch a webhook event to the merchant.

    BUG: Events are dispatched asynchronously with no ordering guarantee.
    A payment.captured event may arrive before payment.authorized because
    they are fired independently. Merchants relying on event ordering
    will see inconsistent state.
    """
    event = {
        "id": f"evt_{id(payload)}",
        "type": event_type,
        "created": datetime.utcnow().isoformat(),
        "data": payload,
    }

    # BUG: fire-and-forget with no sequence number
    asyncio.create_task(_deliver(event, merchant_webhook_url))


async def _deliver(event: dict, url: str):
    """Deliver a single webhook event."""
    import httpx
    async with httpx.AsyncClient() as client:
        await client.post(url, json=event, timeout=10)

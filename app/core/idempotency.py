"""Idempotency key handling for duplicate payment prevention."""
import time

# In-memory store (would be Redis in production)
_store: dict[str, tuple[dict, float]] = {}

# BUG: TTL is only 60 seconds - way too short for payment retries
# Customer retry after timeout (which can be 30s+) may exceed this window
IDEMPOTENCY_TTL_SECONDS = 60  # Should be at least 3600 (1 hour)


async def check_idempotency(key: str) -> dict | None:
    """Check if a request with this key was already processed."""
    if key in _store:
        result, timestamp = _store[key]
        if time.time() - timestamp < IDEMPOTENCY_TTL_SECONDS:
            return result
        else:
            # BUG: Race condition - key expired but deletion not atomic
            del _store[key]
    return None


async def store_idempotency(key: str, result: dict) -> None:
    """Store the result for an idempotency key."""
    _store[key] = (result, time.time())

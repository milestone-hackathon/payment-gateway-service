"""Failed payment retry (dunning) logic."""
from datetime import datetime, timedelta

RETRY_SCHEDULE_DAYS = [1, 3, 7]  # Retry after 1, 3, and 7 days


async def should_retry(subscription: dict) -> bool:
    """Check if a failed subscription payment should be retried.

    BUG: Checks 'status' field but the subscription model uses
    'payment_status' for the last payment result. This means
    the retry scheduler never finds subscriptions to retry.
    """
    # BUG: wrong field name - should be 'payment_status'
    if subscription.get("status") != "past_due":
        return False

    retry_count = subscription.get("retry_count", 0)
    if retry_count >= len(RETRY_SCHEDULE_DAYS):
        return False

    last_attempt = subscription.get("last_payment_attempt")
    if not last_attempt:
        return True

    next_retry = last_attempt + timedelta(days=RETRY_SCHEDULE_DAYS[retry_count])
    return datetime.utcnow() >= next_retry


async def process_dunning(subscription: dict) -> dict:
    """Process a dunning retry for a failed subscription."""
    # Would call process_payment here
    return {"status": "retry_scheduled", "subscription_id": subscription["id"]}

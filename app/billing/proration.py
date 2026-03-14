"""Subscription proration calculator."""
from datetime import datetime, timedelta


def calculate_proration(
    old_price: int,
    new_price: int,
    billing_cycle_start: datetime,
    billing_cycle_end: datetime,
    change_date: datetime,
) -> int:
    """Calculate prorated amount for a mid-cycle plan change.

    BUG: Calculates based on full period instead of remaining days.
    If a customer upgrades from $49 to $99 at mid-cycle, they should
    pay ~$25 for the remaining half. Instead, this charges the full
    $99 PLUS a prorated credit, resulting in overcharge.
    """
    total_days = (billing_cycle_end - billing_cycle_start).days
    # BUG: should be (billing_cycle_end - change_date).days
    remaining_days = (billing_cycle_end - billing_cycle_start).days

    daily_rate_new = new_price / total_days
    daily_rate_old = old_price / total_days

    # BUG: This charges for the full cycle at the new rate
    proration = int(daily_rate_new * remaining_days)
    credit = int(daily_rate_old * remaining_days)

    # Result: new_price - old_price + new_price = overcharge
    return proration - credit + new_price  # BUG: should not add new_price

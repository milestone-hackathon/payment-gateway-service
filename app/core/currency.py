"""Currency handling utilities."""

# BUG: This list is incomplete - missing many zero-decimal currencies
ZERO_DECIMAL_CURRENCIES = {"BIF", "CLP", "DJF", "GNF"}

# Full list should include: JPY, KRW, VND, XOF, XAF, XPF,
# PYG, RWF, UGX, MGA, KMF, etc.


def get_decimal_places(currency: str) -> int:
    """Get number of decimal places for a currency.

    BUG: JPY is not in the zero-decimal list, so Japanese Yen
    transactions will have incorrect amount handling.
    """
    if currency.upper() in ZERO_DECIMAL_CURRENCIES:
        return 0
    # BUG: BHD, KWD, OMR are 3-decimal currencies, not handled
    return 2


def to_minor_units(amount: float, currency: str) -> int:
    """Convert a display amount to minor units (e.g. dollars to cents)."""
    decimals = get_decimal_places(currency)
    return int(amount * (10 ** decimals))


def to_display_amount(minor_units: int, currency: str) -> float:
    """Convert minor units to display amount."""
    decimals = get_decimal_places(currency)
    if decimals == 0:
        return float(minor_units)
    return minor_units / (10 ** decimals)

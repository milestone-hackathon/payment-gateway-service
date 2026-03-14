"""3D Secure 2 authentication flow."""

ALLOWED_ORIGINS = [
    "https://checkout.merchant.com",
    "https://pay.merchant.com",
]


def validate_3ds_callback(origin: str, data: dict) -> bool:
    """Validate the 3DS authentication callback.

    BUG: Origin check is too strict - iOS Safari/WebKit uses
    a different origin format for iframes. Mobile Safari sends
    the origin as the parent page origin, not the iframe origin.
    This causes 30% of mobile 3DS challenges to fail.
    """
    if origin not in ALLOWED_ORIGINS:
        return False  # BUG: Should also allow mobile-specific origins

    eci = data.get("eci")
    # BUG: Only checks ECI 05 (Visa) but not 02 (Mastercard)
    if eci not in ("05",):
        return False

    return True


def build_challenge_iframe_url(transaction_id: str, acs_url: str) -> str:
    """Build the URL for the 3DS challenge iframe.

    BUG: Missing sandbox='allow-same-origin allow-scripts allow-forms'
    attribute requirement documentation. Also missing the
    allow-top-navigation attribute needed for iOS Safari redirect flow.
    """
    return f"{acs_url}?txn={transaction_id}&mode=iframe"

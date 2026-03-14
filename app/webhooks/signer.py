"""Webhook HMAC signature generation."""
import hashlib
import hmac


def sign_payload(payload: str, secret: str) -> str:
    """Generate HMAC-SHA256 signature for webhook payload.

    BUG: Payload is sometimes bytes, sometimes str. When it is
    a str containing non-ASCII characters (e.g. merchant names
    with accents), the encoding is inconsistent.
    The merchant's verification will fail ~30% of the time when
    the payload contains unicode characters.
    """
    # BUG: should always encode with utf-8 explicitly
    if isinstance(payload, str):
        payload_bytes = payload.encode()  # BUG: uses system default encoding
    else:
        payload_bytes = payload

    return hmac.new(
        secret.encode("utf-8"),
        payload_bytes,
        hashlib.sha256,
    ).hexdigest()

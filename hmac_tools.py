import hmac
import hashlib


def generate_hmac(message, secret_key):
    """Generate HMAC using SHA-256."""
    message_bytes = message.encode("utf-8")
    key_bytes = secret_key.encode("utf-8")

    return hmac.new(
        key_bytes,
        message_bytes,
        hashlib.sha256
    ).hexdigest()


def verify_hmac(message, secret_key, received_hmac):
    """Verify message authenticity and integrity."""
    expected_hmac = generate_hmac(message, secret_key)

    return hmac.compare_digest(
        expected_hmac,
        received_hmac
    )
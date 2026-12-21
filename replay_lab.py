import hmac
import hashlib
import secrets


def create_request(message, secret_key):
    nonce = secrets.token_hex(16)

    signed_data = message + nonce

    signature = hmac.new(
        secret_key.encode(),
        signed_data.encode(),
        hashlib.sha256
    ).hexdigest()

    return {
        "message": message,
        "nonce": nonce,
        "signature": signature
    }


def verify_request(request, secret_key):
    signed_data = request["message"] + request["nonce"]

    expected_signature = hmac.new(
        secret_key.encode(),
        signed_data.encode(),
        hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(
        expected_signature,
        request["signature"]
    )


def vulnerable_server(request, secret_key):
    # Verifies authenticity but does not track used nonces.
    return verify_request(request, secret_key)


def protected_server(request, secret_key, used_nonces):

    if not verify_request(request, secret_key):
        return False

    nonce = request["nonce"]

    if nonce in used_nonces:
        return False

    used_nonces.add(nonce)

    return True
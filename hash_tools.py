import hashlib


def generate_sha256(message):
    """Generate SHA-256 hash from a text message."""
    message_bytes = message.encode("utf-8")
    hash_object = hashlib.sha256(message_bytes)

    return hash_object.hexdigest()


def compare_hashes(message1, message2):
    """Compare SHA-256 hashes of two messages."""
    hash1 = generate_sha256(message1)
    hash2 = generate_sha256(message2)

    return hash1 == hash2
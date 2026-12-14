import hashlib
import hmac
import os


def hash_pin(pin, salt=None):
    """Return (salt, hash). The PIN itself is never stored."""
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", pin.encode(), salt, 100_000)
    return salt, digest


def check_pin(pin, salt, stored_digest):
    """Hash the entered PIN with the same salt and compare safely."""
    _, digest = hash_pin(pin, salt)
    return hmac.compare_digest(digest, stored_digest)
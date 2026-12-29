import hashlib
import hmac


def derive(secret: str, purpose: str) -> str:
    """64 hex chars per purpose, so the user manages one secret instead of six."""
    return hmac.new(secret.encode(), purpose.encode(), hashlib.sha256).hexdigest()


def s3_access_key(secret: str) -> str:
    # Garage key ids are GK followed by 24 hex chars
    return f"GK{derive(secret, 's3_access_key')[:24]}"

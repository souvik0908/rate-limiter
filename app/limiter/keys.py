def redis_rate-limit-key(ip: str, path: str) -> str:
    """Generate a Redis key for rate limiting based on IP and path."""
    return f"rate-limit:ip:{ip}:path:{path}"
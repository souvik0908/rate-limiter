import time
from dataclasses import dataclass

from app.config import settings
from app.limiter.keys import build_rate_limit_key
from app.storage.redis_client import redis_client


@dataclass
class RateLimitDecision:
    allowed: bool
    limit: int
    remaining: int
    retry_after: int

@dataclass
class FixedWindowRateLimiter:
    limit: int
    window_seconds: int

    def check(self, ip: str, path: str) -> RateLimitDecision:
        key = build_rate_limit_key(ip=ip, path=path)

        current_count = redis_client.incr(key)

        if current_count == 1:
            redis_client.expire(key, self.window_seconds)

        ttl = redis_client.ttl(key)
        ttl = max(ttl, 0)

        remaining = max(self.limit - current_count, 0)
        allowed = current_count <= self.limit

        retry_after = 0 if allowed else ttl

        return RateLimitDecision(
            allowed=allowed,
            limit=self.limit,
            remaining=remaining,
            retry_after=retry_after,
        )


rate_limiter = FixedWindowRateLimiter(
    limit=settings.RATE_LIMIT_REQUESTS,
    window_seconds=settings.RATE_LIMIT_WINDOW_SECONDS,
)
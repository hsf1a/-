"""令牌桶限流"""
import time
import asyncio


class TokenBucket:
    def __init__(self, rate: int = 40):
        self.rate = rate
        self.tokens = rate
        self.last_refill = time.monotonic()

    async def acquire(self):
        while True:
            now = time.monotonic()
            elapsed = now - self.last_refill
            self.tokens = min(self.rate, self.tokens + elapsed * self.rate)
            self.last_refill = now
            if self.tokens >= 1:
                self.tokens -= 1
                return
            await asyncio.sleep(1 / self.rate)


_rate_limiter: TokenBucket | None = None


def get_rate_limiter() -> TokenBucket:
    global _rate_limiter
    if _rate_limiter is None:
        _rate_limiter = TokenBucket(rate=40)
    return _rate_limiter

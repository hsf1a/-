"""简易内存缓存（Python dict + TTL）"""
import time
import hashlib
import json
from typing import Any


class TTLCache:
    def __init__(self):
        self._store: dict[str, tuple[float, Any]] = {}

    def _key(self, prefix: str, **kwargs) -> str:
        raw = json.dumps(kwargs, sort_keys=True)
        return f"{prefix}:{hashlib.md5(raw.encode()).hexdigest()[:12]}"

    def get(self, prefix: str, **kwargs) -> Any | None:
        k = self._key(prefix, **kwargs)
        entry = self._store.get(k)
        if entry is None:
            return None
        expires, value = entry
        if time.time() > expires:
            del self._store[k]
            return None
        return value

    def set(self, prefix: str, value: Any, ttl: int = 600, **kwargs):
        k = self._key(prefix, **kwargs)
        self._store[k] = (time.time() + ttl, value)

    def clear(self):
        self._store.clear()


cache = TTLCache()

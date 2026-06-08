"""TMDB API 封装"""
import os
import httpx
from app.utils.constants import TMDB_BASE_URL
from app.services.cache import cache
from app.utils.rate_limit import get_rate_limiter

API_KEY = os.getenv("TMDB_API_KEY", "")
ACCESS_TOKEN = os.getenv("TMDB_ACCESS_TOKEN", "")
PROXY_URL = os.getenv("HTTP_PROXY", os.getenv("HTTPS_PROXY", "http://127.0.0.1:7897"))
_client: httpx.AsyncClient | None = None


def _get_client() -> httpx.AsyncClient:
    global _client
    if _client is None:
        headers = {}
        if ACCESS_TOKEN:
            headers["Authorization"] = f"Bearer {ACCESS_TOKEN}"
        params = {"language": "zh-CN", "api_key": API_KEY}
        _client = httpx.AsyncClient(
            base_url=TMDB_BASE_URL,
            params=params,
            headers=headers,
            proxy=PROXY_URL,
            timeout=30.0,
        )
    return _client


async def _get(path: str, cache_ttl: int = 600, **params) -> dict:
    """带缓存和限流的 GET 请求"""
    limiter = get_rate_limiter()
    await limiter.acquire()

    cached = cache.get("tmdb", path=path, **params)
    if cached is not None:
        return cached

    client = _get_client()
    resp = await client.get(path, params=params)
    resp.raise_for_status()
    data = resp.json()
    cache.set("tmdb", data, ttl=cache_ttl, path=path, **params)
    return data


async def get_trending(time_window: str = "week") -> dict:
    return await _get(f"/trending/movie/{time_window}", cache_ttl=900)


async def search_movies(query: str, page: int = 1) -> dict:
    return await _get("/search/movie", cache_ttl=900, query=query, page=page)


async def discover_movies(page: int = 1, **filters) -> dict:
    params = {k: v for k, v in filters.items() if v is not None}
    params["page"] = page
    return await _get("/discover/movie", cache_ttl=600, **params)


async def get_movie_detail(movie_id: int) -> dict:
    return await _get(f"/movie/{movie_id}", cache_ttl=1800)


async def get_movie_credits(movie_id: int) -> dict:
    return await _get(f"/movie/{movie_id}/credits", cache_ttl=1800)


async def get_movie_videos(movie_id: int) -> dict:
    return await _get(f"/movie/{movie_id}/videos", cache_ttl=1800)


async def get_person_movies(person_id: int) -> dict:
    return await _get(f"/person/{person_id}/movie_credits", cache_ttl=1800)

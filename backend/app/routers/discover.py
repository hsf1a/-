"""发现/搜索/热门相关路由"""
from fastapi import APIRouter, Query
from app.services import tmdb
from app.utils.constants import GENRE_NAME_TO_ID

router = APIRouter(tags=["Discover"])


@router.get("/trending")
async def trending(time_window: str = "week"):
    data = await tmdb.get_trending(time_window)
    return {
        "page": data.get("page", 1),
        "total_pages": data.get("total_pages", 1),
        "total_results": data.get("total_results", 0),
        "results": [_simplify(m) for m in data.get("results", [])[:20]],
    }


@router.get("/search")
async def search(q: str = Query(...), page: int = 1):
    data = await tmdb.search_movies(q, page)
    return {
        "page": data.get("page", 1),
        "total_pages": min(data.get("total_pages", 1), 500),
        "total_results": data.get("total_results", 0),
        "results": [_simplify(m) for m in data.get("results", [])],
    }


@router.get("/discover")
async def discover(
    page: int = 1,
    with_genres: str | None = None,
    primary_release_date_gte: str | None = None,
    primary_release_date_lte: str | None = None,
    vote_average_gte: float | None = None,
    with_original_language: str | None = None,
    sort_by: str = "popularity.desc",
):
    # 将中文类型名转为 TMDB genre ID
    genre_ids = None
    if with_genres:
        ids = []
        for name in with_genres.split(","):
            gid = GENRE_NAME_TO_ID.get(name.strip())
            if gid:
                ids.append(str(gid))
        if ids:
            genre_ids = ",".join(ids)

    data = await tmdb.discover_movies(
        page=page,
        with_genres=genre_ids,
        **{"primary_release_date.gte": primary_release_date_gte},
        **{"primary_release_date.lte": primary_release_date_lte},
        **{"vote_average.gte": vote_average_gte},
        with_original_language=with_original_language,
        sort_by=sort_by,
    )
    return {
        "page": data.get("page", 1),
        "total_pages": min(data.get("total_pages", 1), 500),
        "total_results": data.get("total_results", 0),
        "results": [_simplify(m) for m in data.get("results", [])],
    }


def _simplify(m: dict) -> dict:
    return {
        "id": m.get("id"),
        "title": m.get("title"),
        "original_title": m.get("original_title"),
        "overview": m.get("overview", ""),
        "poster_path": m.get("poster_path"),
        "backdrop_path": m.get("backdrop_path"),
        "release_date": m.get("release_date", ""),
        "vote_average": m.get("vote_average", 0),
        "vote_count": m.get("vote_count", 0),
        "genre_ids": m.get("genre_ids", []),
        "original_language": m.get("original_language", ""),
        "popularity": m.get("popularity", 0),
    }

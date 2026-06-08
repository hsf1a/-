"""电影详情相关路由"""
import asyncio
from fastapi import APIRouter
from app.services import tmdb
from app.services.recommendation import (
    compute_similarity, generate_reasons, generate_rating_distribution
)
from app.utils.constants import GENRE_MAP

router = APIRouter(tags=["Movie"])


@router.get("/movie/{movie_id}")
async def movie_detail(movie_id: int):
    data = await tmdb.get_movie_detail(movie_id)
    return {
        "id": data.get("id"),
        "title": data.get("title"),
        "original_title": data.get("original_title"),
        "tagline": data.get("tagline"),
        "overview": data.get("overview", ""),
        "poster_path": data.get("poster_path"),
        "backdrop_path": data.get("backdrop_path"),
        "release_date": data.get("release_date", ""),
        "runtime": data.get("runtime"),
        "vote_average": data.get("vote_average", 0),
        "vote_count": data.get("vote_count", 0),
        "genres": data.get("genres", []),
        "original_language": data.get("original_language", ""),
        "budget": data.get("budget", 0),
        "revenue": data.get("revenue", 0),
        "status": data.get("status", ""),
    }


@router.get("/movie/{movie_id}/credits")
async def movie_credits(movie_id: int):
    data = await tmdb.get_movie_credits(movie_id)
    cast = data.get("cast", [])[:10]
    crew = data.get("crew", [])

    directors = []
    writers = []
    for c in crew:
        if c.get("job") == "Director":
            directors.append(c)
        elif c.get("department") == "Writing":
            writers.append(c)

    return {
        "id": movie_id,
        "cast": [
            {
                "id": c.get("id"),
                "name": c.get("name"),
                "character": c.get("character", ""),
                "profile_path": c.get("profile_path"),
                "order": c.get("order", 0),
            }
            for c in cast
        ],
        "crew": {
            "directors": [
                {"id": d.get("id"), "name": d.get("name"), "profile_path": d.get("profile_path")}
                for d in directors
            ],
            "writers": [
                {"id": w.get("id"), "name": w.get("name"), "profile_path": w.get("profile_path")}
                for w in writers
            ],
        },
    }


@router.get("/movie/{movie_id}/videos")
async def movie_videos(movie_id: int):
    data = await tmdb.get_movie_videos(movie_id)
    results = data.get("results", [])
    trailers = [v for v in results if v.get("type") == "Trailer" and v.get("site") == "YouTube"]
    return {
        "id": movie_id,
        "videos": [
            {"key": v.get("key"), "name": v.get("name"), "site": v.get("site")}
            for v in trailers
        ],
    }


@router.get("/movie/{movie_id}/similar")
async def similar_movies(movie_id: int):
    """自定义推荐算法 - 不依赖 TMDB 原生 similar 接口"""
    # 获取源电影信息
    detail = await tmdb.get_movie_detail(movie_id)
    credits = await tmdb.get_movie_credits(movie_id)

    directors = [
        c["name"] for c in credits.get("crew", [])
        if c.get("job") == "Director"
    ]
    source = {
        "id": movie_id,
        "directors": directors,
        "genre_ids": [g["id"] for g in detail.get("genres", [])],
        "vote_average": detail.get("vote_average", 0),
        "release_year": int(detail.get("release_date", "2000-01-01")[:4]) if detail.get("release_date") else 2000,
    }

    # 构建候选池
    candidates = {}

    # 同导演作品
    for d in credits.get("crew", []):
        if d.get("job") == "Director" and d.get("id"):
            person_data = await tmdb.get_person_movies(d["id"])
            for m in person_data.get("cast", [])[:10]:
                if m.get("id") != movie_id:
                    candidates[m["id"]] = m

    # 同类型 Top 作品
    genre_ids = [str(g["id"]) for g in detail.get("genres", [])][:2]
    if genre_ids:
        genre_data = await tmdb.discover_movies(
            with_genres=",".join(genre_ids),
            sort_by="vote_average.desc",
        )
        for m in genre_data.get("results", [])[:20]:
            if m.get("id") != movie_id:
                candidates[m["id"]] = m

    # 计算相似度
    scored = []
    for mid, m in candidates.items():
        candidate = {
            "id": mid,
            "directors": [],  # 简化：候选不查详细 credit
            "genre_ids": m.get("genre_ids", []),
            "vote_average": m.get("vote_average", 0),
            "release_year": int(m.get("release_date", "2000-01-01")[:4]) if m.get("release_date") else 2000,
        }
        score = compute_similarity(source, candidate)
        reasons = generate_reasons(source, candidate)
        scored.append((score, m, reasons))

    scored.sort(key=lambda x: x[0], reverse=True)

    return {
        "movie_id": movie_id,
        "similar": [
            {
                "id": m.get("id"),
                "title": m.get("title"),
                "poster_path": m.get("poster_path"),
                "vote_average": m.get("vote_average", 0),
                "release_date": m.get("release_date", ""),
                "genre_ids": m.get("genre_ids", []),
                "similarity_score": round(score, 3),
                "match_reasons": reasons,
            }
            for score, m, reasons in scored[:5]
        ],
    }


@router.get("/movie/{movie_id}/rating-distribution")
async def rating_distribution(movie_id: int):
    data = await tmdb.get_movie_detail(movie_id)
    result = generate_rating_distribution(
        data.get("vote_average", 0),
        data.get("vote_count", 0),
    )
    result["movie_id"] = movie_id
    return result


@router.get("/person/{person_id}/movies")
async def person_movies(person_id: int):
    data = await tmdb.get_person_movies(person_id)
    combined = data.get("cast", []) + data.get("crew", [])
    seen = {}
    unique = []
    for m in combined:
        mid = m.get("id")
        if mid and mid not in seen:
            seen[mid] = True
            unique.append(m)

    unique.sort(key=lambda x: x.get("popularity", 0) or 0, reverse=True)
    return {
        "person_id": person_id,
        "movies": [
            {
                "id": m.get("id"),
                "title": m.get("title"),
                "poster_path": m.get("poster_path"),
                "release_date": m.get("release_date", ""),
                "vote_average": m.get("vote_average", 0),
                "popularity": m.get("popularity", 0),
            }
            for m in unique[:20]
        ],
    }

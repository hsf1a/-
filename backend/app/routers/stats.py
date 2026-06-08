"""统计分析相关路由"""
import asyncio
from collections import Counter
from fastapi import APIRouter, Query
from app.services import tmdb
from app.utils.constants import GENRE_MAP

router = APIRouter(tags=["Stats"])


@router.get("/stats/yearly-trend")
async def yearly_trend(
    region: str | None = None,
    years: int = 30,
):
    """近 N 年每年电影数量趋势"""
    import datetime
    current_year = datetime.date.today().year

    tasks = []
    year_list = list(range(current_year - years, current_year + 1))
    region_param = region.upper() if region else None

    async def count_for_year(year: int):
        params = {
            "sort_by": "popularity.desc",
            **{"primary_release_date.gte": f"{year}-01-01"},
            **{"primary_release_date.lte": f"{year}-12-31"},
        }
        if region_param:
            region_codes = {
                "US": "en", "CN": "zh", "JP": "ja", "KR": "ko",
            }
            lang = region_codes.get(region_param)
            if lang:
                params["with_original_language"] = lang

        data = await tmdb.discover_movies(**params)
        return {"year": year, "count": data.get("total_results", 0)}

    tasks = [count_for_year(y) for y in year_list]
    results = await asyncio.gather(*tasks)

    return {"region": region, "trend": results}


@router.get("/stats/genre-distribution")
async def genre_distribution():
    """类型分布（采样 Top 电影）"""
    data = await tmdb.discover_movies(sort_by="popularity.desc")
    movies = data.get("results", [])[:100]

    genre_counter: Counter = Counter()
    genre_ratings: dict[int, list[float]] = {}

    for m in movies:
        for gid in m.get("genre_ids", []):
            genre_counter[gid] += 1
            if gid not in genre_ratings:
                genre_ratings[gid] = []
            genre_ratings[gid].append(m.get("vote_average", 0))

    distribution = []
    for gid, count in genre_counter.most_common():
        name = GENRE_MAP.get(gid, f"未知({gid})")
        avg = sum(genre_ratings.get(gid, [0])) / max(len(genre_ratings.get(gid, [1])), 1)
        distribution.append({
            "genre_id": gid,
            "genre_name": name,
            "count": count,
            "avg_vote": round(avg, 1),
        })

    return {"distribution": distribution}


@router.get("/stats/top-people")
async def top_people(
    type: str = Query(default="director", description="director or actor"),
    limit: int = 10,
):
    """导演/演员作品排行榜（基于近 5 年热门电影采样）"""
    import datetime
    current_year = datetime.date.today().year

    data = await tmdb.discover_movies(
        sort_by="popularity.desc",
        **{"primary_release_date.gte": f"{current_year - 5}-01-01"},
    )

    people_counter: Counter = Counter()
    people_info: dict[int, dict] = {}

    movies = data.get("results", [])[:80]

    async def process_movie(m):
        credits = await tmdb.get_movie_credits(m["id"])
        if type == "director":
            targets = [c for c in credits.get("crew", []) if c.get("job") == "Director"]
        else:
            targets = credits.get("cast", [])[:5]

        result = []
        for p in targets:
            pid = p.get("id")
            if pid:
                result.append({
                    "id": pid,
                    "name": p.get("name"),
                    "profile_path": p.get("profile_path"),
                })
        return result

    all_people = await asyncio.gather(*[process_movie(m) for m in movies[:20]])

    for people in all_people:
        for p in people:
            pid = p["id"]
            people_counter[pid] += 1
            if pid not in people_info:
                people_info[pid] = p

    rankings = []
    for pid, count in people_counter.most_common(limit):
        info = people_info[pid]
        rankings.append({
            "id": pid,
            "name": info["name"],
            "profile_path": info.get("profile_path"),
            "movie_count": count,
        })

    return {"type": type, "rankings": rankings}


@router.get("/stats/total-movies")
async def total_movies():
    """获取 TMDB 收录电影总数（近似）"""
    data = await tmdb.discover_movies()
    return {"total": data.get("total_results", 0)}

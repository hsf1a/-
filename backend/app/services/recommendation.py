"""自定义推荐算法"""
import math


def compute_similarity(source: dict, candidate: dict) -> float:
    """
    四维加权相似度：
    - 导演一致 40%
    - 类型重叠 (Jaccard) 30%
    - 评分接近度 20%
    - 年代接近度 10%
    """
    score = 0.0

    # 导演一致 (40%)
    src_dirs = set(source.get("directors", []))
    cand_dirs = set(candidate.get("directors", []))
    if src_dirs and cand_dirs:
        shared = src_dirs & cand_dirs
        score += 0.4 * (len(shared) / len(cand_dirs))

    # 类型重叠 Jaccard (30%)
    src_genres = set(source.get("genre_ids", []))
    cand_genres = set(candidate.get("genre_ids", []))
    if src_genres and cand_genres:
        overlap = len(src_genres & cand_genres)
        union = len(src_genres | cand_genres)
        score += 0.3 * (overlap / union)

    # 评分接近度 (20%)
    src_rating = float(source.get("vote_average", 0))
    cand_rating = float(candidate.get("vote_average", 0))
    rating_diff = abs(src_rating - cand_rating)
    score += 0.2 * (1 - min(rating_diff, 10) / 10)

    # 年代接近度 (10%)
    src_year = int(source.get("release_year", 0))
    cand_year = int(candidate.get("release_year", 0))
    year_diff = abs(src_year - cand_year)
    score += 0.1 * (1 - min(year_diff, 30) / 30)

    return score


def generate_reasons(source: dict, candidate: dict) -> list[str]:
    """生成推荐理由标签"""
    reasons = []
    src_dirs = set(source.get("directors", []))
    cand_dirs = set(candidate.get("directors", []))

    if src_dirs & cand_dirs:
        reasons.append("同导演")

    src_g = set(source.get("genre_ids", []))
    cand_g = set(candidate.get("genre_ids", []))
    if src_g and cand_g:
        jaccard = len(src_g & cand_g) / len(src_g | cand_g)
        if jaccard >= 0.5:
            reasons.append("同类型")

    rating_diff = abs(float(source.get("vote_average", 0)) - float(candidate.get("vote_average", 0)))
    if rating_diff <= 0.5:
        reasons.append("评分相近")

    year_diff = abs(int(source.get("release_year", 0)) - int(candidate.get("release_year", 0)))
    if year_diff <= 3:
        reasons.append("同时代")

    return reasons[:2]


def generate_rating_distribution(vote_average: float, vote_count: int) -> dict:
    """
    用 TMDB 的 vote_average 和 vote_count 模拟正态分布评分。
    返回 { stars: [1..5], counts: [...], percentages: [...] }
    """
    mean = vote_average / 2  # 映射到 1-5 星 (10分制->5星制)
    std = 0.8 + (500 / max(vote_count, 100))  # 样本越大越集中

    stars = [1, 2, 3, 4, 5]
    raw = []
    for s in stars:
        val = math.exp(-((s - mean) ** 2) / (2 * std * std))
        raw.append(val)

    total = sum(raw)
    counts = [round(vote_count * r / total) for r in raw]
    percentages = [round(c / max(sum(counts), 1) * 100, 1) for c in counts]

    return {
        "movie_id": 0,
        "vote_average": vote_average,
        "vote_count": vote_count,
        "distribution": [
            {"star": s, "count": c, "percentage": p}
            for s, c, p in zip(stars, counts, percentages)
        ]
    }

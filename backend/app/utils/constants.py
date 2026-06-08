"""TMDB Genre ID 映射表及其他常量"""

GENRE_MAP = {
    28: "动作", 12: "冒险", 16: "动画", 35: "喜剧",
    80: "犯罪", 99: "纪录", 18: "剧情", 10751: "家庭",
    14: "奇幻", 36: "历史", 27: "恐怖", 10402: "音乐",
    9648: "悬疑", 10749: "爱情", 878: "科幻", 10770: "电视电影",
    53: "惊悚", 10752: "战争", 37: "西部",
}

GENRE_NAME_TO_ID = {v: k for k, v in GENRE_MAP.items()}

LANGUAGE_MAP = {
    "en": "英语", "zh": "中文", "ja": "日语",
    "ko": "韩语", "fr": "法语", "de": "德语",
}

TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p"

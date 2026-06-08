"""Pydantic 请求/响应模型"""
from pydantic import BaseModel
from typing import Optional


class MovieSummary(BaseModel):
    id: int
    title: str
    original_title: str
    overview: str
    poster_path: Optional[str] = None
    backdrop_path: Optional[str] = None
    release_date: str
    vote_average: float
    vote_count: int
    genre_ids: list[int]
    original_language: str
    popularity: float


class PaginatedResponse(BaseModel):
    page: int
    total_pages: int
    total_results: int
    results: list[MovieSummary]

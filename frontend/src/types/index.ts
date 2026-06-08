// 电影摘要（列表用）
export interface MovieSummary {
  id: number
  title: string
  original_title: string
  overview: string
  poster_path: string | null
  backdrop_path: string | null
  release_date: string
  vote_average: number
  vote_count: number
  genre_ids: number[]
  original_language: string
  popularity: number
}

// 电影详情
export interface MovieDetail extends MovieSummary {
  tagline: string | null
  runtime: number | null
  genres: Genre[]
  budget: number
  revenue: number
  status: string
}

export interface Genre {
  id: number
  name: string
}

// 演职员
export interface CastMember {
  id: number
  name: string
  character: string
  profile_path: string | null
  order: number
}

export interface CrewMember {
  id: number
  name: string
  job?: string
  department?: string
  profile_path: string | null
}

export interface Credits {
  id: number
  cast: CastMember[]
  crew: { directors: CrewMember[]; writers: CrewMember[] }
}

// 分页
export interface PaginatedResponse<T> {
  page: number
  total_pages: number
  total_results: number
  results: T[]
}

// 相似推荐
export interface SimilarMovie {
  id: number
  title: string
  poster_path: string | null
  vote_average: number
  release_date: string
  genre_ids: number[]
  similarity_score: number
  match_reasons: string[]
}

// 评分分布
export interface RatingDistItem {
  star: number
  count: number
  percentage: number
}

// 收藏清单
export interface CollectionList {
  id: string
  name: string
  createdAt: string
  movieIds: number[]
}

// 收藏的电影
export interface CollectedMovie {
  id: number
  title: string
  poster_path: string | null
  release_date: string
  vote_average: number
  genres: string[]
  addedAt: string
}

// localStorage 持久化格式
export interface PersistedState {
  lists: CollectionList[]
  movies: Record<number, CollectedMovie>
}

// 统计数据
export interface YearlyTrendItem {
  year: number
  count: number
}

export interface GenreDistItem {
  genre_id: number
  genre_name: string
  count: number
  avg_vote: number
}

export interface PeopleRankItem {
  id: number
  name: string
  profile_path: string | null
  movie_count: number
}

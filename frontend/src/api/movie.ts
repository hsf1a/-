import api from './index'
import type {
  MovieSummary, MovieDetail, Credits, SimilarMovie,
  RatingDistItem, PaginatedResponse,
} from '@/types'

export async function fetchTrending(): Promise<PaginatedResponse<MovieSummary>> {
  const { data } = await api.get('/trending')
  return data
}

export async function searchMovies(q: string, page = 1): Promise<PaginatedResponse<MovieSummary>> {
  const { data } = await api.get('/search', { params: { q, page } })
  return data
}

export async function discoverMovies(params: Record<string, any>): Promise<PaginatedResponse<MovieSummary>> {
  const { data } = await api.get('/discover', { params })
  return data
}

export async function fetchMovieDetail(id: number): Promise<MovieDetail> {
  const { data } = await api.get(`/movie/${id}`)
  return data
}

export async function fetchMovieCredits(id: number): Promise<Credits> {
  const { data } = await api.get(`/movie/${id}/credits`)
  return data
}

export async function fetchMovieVideos(id: number): Promise<{ id: number; videos: { key: string; name: string; site: string }[] }> {
  const { data } = await api.get(`/movie/${id}/videos`)
  return data
}

export async function fetchSimilarMovies(id: number): Promise<{ movie_id: number; similar: SimilarMovie[] }> {
  const { data } = await api.get(`/movie/${id}/similar`)
  return data
}

export async function fetchRatingDistribution(id: number): Promise<{
  movie_id: number
  vote_average: number
  vote_count: number
  distribution: RatingDistItem[]
}> {
  const { data } = await api.get(`/movie/${id}/rating-distribution`)
  return data
}

export async function fetchPersonMovies(personId: number): Promise<{
  person_id: number
  movies: MovieSummary[]
}> {
  const { data } = await api.get(`/person/${personId}/movies`)
  return data
}

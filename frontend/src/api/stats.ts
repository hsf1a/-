import api from './index'
import type { YearlyTrendItem, GenreDistItem, PeopleRankItem } from '@/types'

export async function fetchYearlyTrend(region?: string): Promise<{ region: string | null; trend: YearlyTrendItem[] }> {
  const { data } = await api.get('/stats/yearly-trend', { params: { region } })
  return data
}

export async function fetchGenreDistribution(): Promise<{ distribution: GenreDistItem[] }> {
  const { data } = await api.get('/stats/genre-distribution')
  return data
}

export async function fetchTopPeople(type: 'director' | 'actor', limit = 10): Promise<{ type: string; rankings: PeopleRankItem[] }> {
  const { data } = await api.get('/stats/top-people', { params: { type, limit } })
  return data
}

export async function fetchTotalMovies(): Promise<{ total: number }> {
  const { data } = await api.get('/stats/total-movies')
  return data
}

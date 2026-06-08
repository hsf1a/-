import { defineStore } from 'pinia'
import { ref, reactive } from 'vue'

export const useMovieStore = defineStore('movie', () => {
  const searchQuery = ref('')
  const filters = reactive({
    genres: [] as string[],
    yearFrom: 2010,
    yearTo: 2026,
    minRating: 6.0,
    language: '',
    sortBy: 'popularity.desc',
  })
  const currentPage = ref(1)

  function setSearch(q: string) {
    searchQuery.value = q
    currentPage.value = 1
  }

  function setFilter(key: string, value: any) {
    ;(filters as any)[key] = value
    currentPage.value = 1
  }

  function resetFilters() {
    filters.genres = []
    filters.yearFrom = 2010
    filters.yearTo = 2026
    filters.minRating = 6.0
    filters.language = ''
    filters.sortBy = 'popularity.desc'
    searchQuery.value = ''
    currentPage.value = 1
  }

  function buildApiParams(): Record<string, any> {
    const params: Record<string, any> = {}
    if (filters.genres.length) params.with_genres = filters.genres.join(',')
    if (filters.yearFrom > 1900) params.primary_release_date_gte = `${filters.yearFrom}-01-01`
    if (filters.yearTo < 2027) params.primary_release_date_lte = `${filters.yearTo}-12-31`
    if (filters.minRating > 0) params.vote_average_gte = filters.minRating
    if (filters.language) params.with_original_language = filters.language
    params.sort_by = filters.sortBy
    return params
  }

  return { searchQuery, filters, currentPage, setSearch, setFilter, resetFilters, buildApiParams }
})

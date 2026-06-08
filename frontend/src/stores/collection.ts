import { defineStore } from 'pinia'
import { ref, computed, watch } from 'vue'
import type { CollectionList, CollectedMovie, PersistedState } from '@/types'

const STORAGE_KEY = 'yingmi_collection'

function load(): PersistedState {
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    if (raw) return JSON.parse(raw)
  } catch { /* ignore */ }
  return { lists: [], movies: {} }
}

function save(state: PersistedState) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state))
}

export const useCollectionStore = defineStore('collection', () => {
  const persisted = load()
  const lists = ref<CollectionList[]>(persisted.lists)
  const movies = ref<Record<number, CollectedMovie>>(persisted.movies)
  const activeListId = ref<string>(lists.value[0]?.id || '')

  const activeList = computed(() =>
    lists.value.find((l) => l.id === activeListId.value)
  )

  const activeMovies = computed(() =>
    (activeList.value?.movieIds || [])
      .map((id) => movies.value[id])
      .filter(Boolean)
  )

  function persistStore() {
    save({ lists: lists.value, movies: movies.value })
  }

  function createList(name: string) {
    const id = crypto.randomUUID?.() || Date.now().toString(36)
    lists.value.push({ id, name, createdAt: new Date().toISOString(), movieIds: [] })
    if (!activeListId.value) activeListId.value = id
    persistStore()
  }

  function deleteList(id: string) {
    lists.value = lists.value.filter((l) => l.id !== id)
    if (activeListId.value === id) activeListId.value = lists.value[0]?.id || ''
    persistStore()
  }

  function renameList(id: string, name: string) {
    const list = lists.value.find((l) => l.id === id)
    if (list) list.name = name
    persistStore()
  }

  function addMovie(movieId: number, movieData: CollectedMovie, listId?: string) {
    const targetId = listId || activeListId.value
    if (!targetId) return

    if (!movies.value[movieId]) {
      movies.value[movieId] = movieData
    }

    const list = lists.value.find((l) => l.id === targetId)
    if (list && !list.movieIds.includes(movieId)) {
      list.movieIds.push(movieId)
    }
    persistStore()
  }

  function removeMovie(movieId: number, listId?: string) {
    const targetId = listId || activeListId.value
    if (!targetId) return
    const list = lists.value.find((l) => l.id === targetId)
    if (list) {
      list.movieIds = list.movieIds.filter((id) => id !== movieId)
    }
    persistStore()
  }

  function isCollected(movieId: number, listId?: string): boolean {
    const targetId = listId || activeListId.value
    if (!targetId) return false
    const list = lists.value.find((l) => l.id === targetId)
    return list?.movieIds.includes(movieId) ?? false
  }

  function exportCSV(listId?: string): string {
    const targetId = listId || activeListId.value
    const list = lists.value.find((l) => l.id === targetId)
    if (!list) return ''
    const rows = ['movie_id,title,release_date,vote_average,genres,added_at']
    for (const mid of list.movieIds) {
      const m = movies.value[mid]
      if (m) {
        rows.push(`${m.id},"${m.title}",${m.release_date},${m.vote_average},"${m.genres.join('/')}",${m.addedAt}`)
      }
    }
    return rows.join('\n')
  }

  return {
    lists, movies, activeListId, activeList, activeMovies,
    createList, deleteList, renameList, addMovie, removeMovie,
    isCollected, exportCSV, persistStore,
  }
})

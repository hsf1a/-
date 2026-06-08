<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useMovieStore } from '@/stores/movie'
import { searchMovies, discoverMovies } from '@/api/movie'
import type { MovieSummary } from '@/types'

const route = useRoute()
const router = useRouter()
const store = useMovieStore()

const movies = ref<MovieSummary[]>([])
const totalResults = ref(0)
const totalPages = ref(0)
const loading = ref(false)

async function load() {
  loading.value = true
  try {
    const params = store.buildApiParams()
    let data
    if (store.searchQuery) {
      data = await searchMovies(store.searchQuery, store.currentPage)
    } else {
      data = await discoverMovies({ ...params, page: store.currentPage })
    }
    movies.value = data.results
    totalResults.value = data.total_results
    totalPages.value = data.total_pages
  } catch {
    movies.value = []
  }
  loading.value = false
}

function goPage(n: number) { store.currentPage = n; load() }
function goMovie(id: number) { router.push(`/movie/${id}`) }
function posterUrl(p: string | null) { return p ? `https://image.tmdb.org/t/p/w342${p}` : '' }

onMounted(() => {
  if (route.query.q) store.searchQuery = route.query.q as string
  if (route.query.with_genres) store.filters.genres = (route.query.with_genres as string).split(',')
  load()
})
</script>

<template>
  <div class="rs-header">
    <span class="cnt">共 <strong>{{ totalResults }}</strong> 部电影</span>
    <span style="font-size:12px;color:var(--text-muted)">第 {{ store.currentPage }} 页 / {{ totalPages || 1 }} 页</span>
  </div>
  <div v-if="loading" style="text-align:center;padding:40px;color:var(--text-muted)">加载中...</div>
  <div v-else class="movie-grid">
    <div v-for="m in movies" :key="m.id" class="movie-card" @click="goMovie(m.id)">
      <img v-if="m.poster_path" :src="posterUrl(m.poster_path)" class="poster-img" />
      <div v-else class="poster">{{ m.title[0] }}</div>
      <div class="info">
        <div class="title">{{ m.title }}</div>
        <div class="meta"><span class="rating">★ {{ m.vote_average?.toFixed(1) }}</span><span class="year">{{ m.release_date?.slice(0,4) }}</span></div>
      </div>
    </div>
    <div v-if="movies.length===0" class="empty-state"><div class="icon">🔍</div><p>没有匹配的电影</p></div>
  </div>
  <div class="pag-row" v-if="totalPages > 1">
    <button class="pag-btn" :disabled="store.currentPage<=1" @click="goPage(store.currentPage-1)">◀</button>
    <button v-for="i in Math.min(totalPages,7)" :key="i" class="pag-btn" :class="{active:i===store.currentPage}" @click="goPage(i)">{{ i }}</button>
    <button class="pag-btn" :disabled="store.currentPage>=totalPages" @click="goPage(store.currentPage+1)">▶</button>
  </div>
</template>

<style scoped>
.rs-header{display:flex;justify-content:space-between;margin-bottom:12px}.cnt{font-size:13px;color:var(--text-dim)}
.movie-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.movie-card{background:var(--bg-card);border-radius:10px;overflow:hidden;border:1px solid var(--border-light);cursor:pointer;transition:transform .25s,box-shadow .25s}
.movie-card:hover{transform:scale(1.02);box-shadow:var(--shadow-sm);border-color:var(--border)}
.poster-img{width:100%;aspect-ratio:2/3;object-fit:cover;display:block}
.poster{width:100%;aspect-ratio:2/3;display:flex;align-items:center;justify-content:center;font-size:42px;background:var(--input-bg)}
.info{padding:10px 12px 12px}.title{font-size:13px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-bottom:3px}
.meta{font-size:11px;color:var(--text-dim)}.rating{color:var(--star);font-weight:600}.year{color:var(--text-muted)}
.empty-state{text-align:center;padding:40px;color:var(--text-muted);grid-column:1/-1}.empty-state .icon{font-size:36px;margin-bottom:8px}
.pag-row{display:flex;justify-content:center;margin-top:18px;gap:4px}
.pag-btn{width:32px;height:32px;display:flex;align-items:center;justify-content:center;border-radius:8px;background:var(--bg-card);border:1px solid var(--border-light);color:var(--text);font-size:12px;font-weight:500;cursor:pointer;font-family:var(--font)}.pag-btn:hover{border-color:var(--accent)}.pag-btn.active{background:var(--accent);color:#fff;border-color:var(--accent)}
@media(max-width:1024px){.movie-grid{grid-template-columns:repeat(3,1fr)}}
@media(max-width:640px){.movie-grid{grid-template-columns:repeat(2,1fr)}}
</style>

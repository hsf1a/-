<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { fetchTrending } from '@/api/movie'
import { fetchTotalMovies } from '@/api/stats'
import type { MovieSummary } from '@/types'

const router = useRouter()
const trending = ref<MovieSummary[]>([])
const totalMovies = ref(0)

const genres = ['动作','冒险','科幻','喜剧','犯罪','剧情','纪录','恐怖','悬疑','爱情','动画','战争']

onMounted(async () => {
  try { const d = await fetchTrending(); trending.value = d.results.slice(0, 8) } catch {}
  try { const d = await fetchTotalMovies(); totalMovies.value = d.total } catch {}
})

function goDiscover(genre?: string) {
  if (genre) router.push({ path: '/discover', query: { with_genres: genre } })
  else router.push('/discover')
}
function goMovie(id: number) { router.push(`/movie/${id}`) }
function posterUrl(path: string | null) {
  return path ? `https://image.tmdb.org/t/p/w342${path}` : ''
}
</script>

<template>
  <div class="home-hero"><h2>发现你的下一部最爱</h2><p>探索影史佳作，用数据读懂电影</p></div>
  <div class="trend-label">🔥 今日热门 <span class="badge">LIVE</span></div>
  <div class="h-scroll">
    <div v-for="m in trending" :key="m.id" class="movie-card" @click="goMovie(m.id)">
      <img v-if="m.poster_path" :src="posterUrl(m.poster_path)" class="poster-img" />
      <div v-else class="poster">{{ m.title[0] }}</div>
      <div class="info"><div class="title">{{ m.title }}</div><div class="meta"><span class="rating">★ {{ m.vote_average?.toFixed(1) }}</span><span class="year">{{ m.release_date?.slice(0,4) }}</span></div></div>
    </div>
  </div>
  <div style="margin:22px 0"><div class="section-title">类型速查</div>
    <div class="tag-cloud"><span v-for="g in genres" :key="g" class="tag" @click="goDiscover(g)">{{ g }}</span></div>
  </div>
  <div class="stats-entry" @click="router.push('/dashboard')">
    <div class="icon">📊</div><div><div class="num">{{ totalMovies.toLocaleString() }}</div><div class="label">部电影已收录</div></div><div class="arrow">→</div>
  </div>
</template>

<style scoped>
.home-hero{text-align:center;padding:4px 0 20px}
.home-hero h2{font-size:26px;font-weight:600;margin-bottom:4px}
.home-hero p{color:var(--text-dim);font-size:14px}
.trend-label{font-size:15px;font-weight:600;margin-bottom:10px;display:flex;align-items:center;gap:8px}
.badge{font-size:10px;padding:3px 8px;border-radius:100px;background:var(--accent);color:#fff}
.h-scroll{display:flex;gap:14px;overflow-x:auto;padding-bottom:6px}
.h-scroll .movie-card{min-width:170px;flex-shrink:0}
.movie-card{background:var(--bg-card);border-radius:10px;overflow:hidden;border:1px solid var(--border-light);cursor:pointer;transition:transform .25s,box-shadow .25s}
.movie-card:hover{transform:scale(1.02);box-shadow:var(--shadow-sm);border-color:var(--border)}
.poster-img{width:100%;aspect-ratio:2/3;object-fit:cover;display:block}
.poster{width:100%;aspect-ratio:2/3;display:flex;align-items:center;justify-content:center;font-size:42px;background:var(--input-bg)}
.info{padding:10px 12px 12px}
.title{font-size:13px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-bottom:3px}
.meta{font-size:11px;color:var(--text-dim);display:flex;align-items:center;gap:8px}
.rating{color:var(--star);font-weight:600}
.year{color:var(--text-muted)}
.section-title{font-size:16px;font-weight:600;margin-bottom:12px}
.tag-cloud{display:flex;flex-wrap:wrap;gap:8px}
.tag{padding:7px 18px;border-radius:50px;font-size:13px;font-weight:500;background:var(--bg-card);color:var(--text-dim);cursor:pointer;border:1px solid var(--border-light);transition:.3s}
.tag:hover{background:var(--accent);color:#fff;border-color:var(--accent)}
.stats-entry{background:var(--glass);backdrop-filter:blur(10px);border-radius:10px;padding:16px 22px;display:flex;align-items:center;gap:12px;cursor:pointer;margin-top:14px;transition:.3s}
.stats-entry:hover{background:var(--tab-active-bg)}.stats-entry .icon{font-size:26px}.stats-entry .num{font-size:24px;font-weight:600;color:var(--accent)}.stats-entry .label{font-size:13px;color:var(--text-dim)}.stats-entry .arrow{margin-left:auto;color:var(--text-dim)}
</style>

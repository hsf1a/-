<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { fetchMovieDetail, fetchMovieCredits, fetchMovieVideos, fetchSimilarMovies, fetchRatingDistribution } from '@/api/movie'
import { useCollectionStore } from '@/stores/collection'
import type { MovieDetail, CastMember, CrewMember, SimilarMovie, RatingDistItem } from '@/types'

const route = useRoute()
const colStore = useCollectionStore()

const movie = ref<MovieDetail | null>(null)
const cast = ref<CastMember[]>([])
const directors = ref<CrewMember[]>([])
const videos = ref<{key:string;name:string}[]>([])
const similar = ref<SimilarMovie[]>([])
const ratingDist = ref<RatingDistItem[]>([])
const voteCount = ref(0)
const wishlisted = ref(false)

function poster(p: string|null, size='w342') { return p ? `https://image.tmdb.org/t/p/${size}${p}` : '' }
function toggleWishlist() { wishlisted.value = !wishlisted.value }

onMounted(async () => {
  const id = Number(route.params.id)
  try {
    const [d, c, v, s, r] = await Promise.all([
      fetchMovieDetail(id), fetchMovieCredits(id), fetchMovieVideos(id),
      fetchSimilarMovies(id), fetchRatingDistribution(id),
    ])
    movie.value = d; cast.value = c.cast; directors.value = c.crew.directors
    videos.value = v.videos; similar.value = s.similar
    ratingDist.value = r.distribution; voteCount.value = r.vote_count
  } catch {}
})
</script>

<template>
  <div v-if="movie" class="detail-page">
    <div class="detail-hero">
      <div class="hero-overlay" />
      <div class="hero-content">
        <img v-if="movie.poster_path" :src="poster(movie.poster_path)" class="poster-lg" />
        <div v-else class="poster-lg-fb">🎬</div>
        <div class="info-col">
          <div class="movie-title">{{ movie.title }} <span style="font-weight:400;font-size:18px;color:var(--text-dim)">{{ movie.original_title }}</span></div>
          <div class="tagline" v-if="movie.tagline">"{{ movie.tagline }}"</div>
          <div class="rating-row">
            <span class="stars">★★★★★</span>
            <span style="font-size:22px;font-weight:600;color:var(--star)">{{ movie.vote_average?.toFixed(1) }}</span>
            <span class="count">{{ movie.vote_count?.toLocaleString() }} 人评价</span>
          </div>
          <div class="actions">
            <button class="btn-wishlist" :class="{active:wishlisted}" @click="toggleWishlist">{{ wishlisted ? '❤️ 已收藏' : '🤍 想看' }}</button>
          </div>
        </div>
      </div>
    </div>
    <div class="detail-grid">
      <div class="ds"><h3>基本信息</h3>
        <table class="it"><tr><td>导演</td><td>{{ directors.map(d=>d.name).join('、')||'未知' }}</td></tr>
        <tr><td>类型</td><td><span v-for="g in movie.genres" :key="g.id" class="gt">{{ g.name }}</span></td></tr>
        <tr><td>时长</td><td>{{ movie.runtime ? Math.floor(movie.runtime/60)+'h '+movie.runtime%60+'min' : '未知' }}</td></tr>
        <tr><td>上映</td><td>{{ movie.release_date }}</td></tr></table>
      </div>
      <div class="ds"><h3>主要演员</h3>
        <div class="cast-scroll">
          <div v-for="c in cast.slice(0,10)" :key="c.id" class="cast-item">
            <img v-if="c.profile_path" :src="poster(c.profile_path,'w185')" class="avatar-img" />
            <div v-else class="avatar-fb">{{ c.name[0] }}</div>
            <div class="name">{{ c.name }}</div><div class="role">{{ c.character }}</div>
          </div>
        </div>
      </div>
      <div class="ds"><h3>剧情简介</h3><p class="ov">{{ movie.overview || '暂无简介' }}</p></div>
      <div class="ds"><h3>评分分布</h3>
        <div class="chart-bars">
          <div v-for="d in ratingDist" :key="d.star" style="text-align:center">
            <div class="bar" :style="{height:(d.percentage||5)+'%'}" /><span style="font-size:9px;color:var(--text-muted);display:block;margin-top:3px">{{ d.star }}★</span>
          </div>
        </div>
      </div>
      <div class="ds full"><h3>相似推荐</h3>
        <div class="h-scroll"><div v-for="s in similar" :key="s.id" class="movie-card-sm" @click="$router.push(`/movie/${s.id}`)"><img v-if="s.poster_path" :src="poster(s.poster_path)" class="poster-sm" /><div v-else class="poster-sm-fb">🎬</div><div class="info"><div class="title">{{ s.title }}</div><div class="meta"><span class="rating">★ {{ s.vote_average?.toFixed(1) }}</span></div><div style="font-size:9px;color:var(--accent);margin-top:3px">{{ s.match_reasons?.join(' · ') }}</div></div></div></div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.detail-hero{border-radius:10px;overflow:hidden;min-height:300px;display:flex;align-items:flex-end;position:relative;background:#1A1A2E;margin-bottom:14px}
.hero-overlay{position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.82) 0%,rgba(0,0,0,.35) 60%,rgba(0,0,0,.08) 100%)}
.hero-content{position:relative;z-index:1;padding:24px;display:flex;gap:18px;align-items:flex-end;width:100%}
.poster-lg{width:140px;aspect-ratio:2/3;border-radius:10px;object-fit:cover;box-shadow:0 8px 32px rgba(0,0,0,.5)}
.poster-lg-fb{width:140px;aspect-ratio:2/3;border-radius:10px;background:#282840;display:flex;align-items:center;justify-content:center;font-size:46px}
.info-col{flex:1}.movie-title{font-size:26px;font-weight:600;margin-bottom:2px}
.tagline{font-size:13px;color:var(--accent);font-style:italic;margin-bottom:8px}
.rating-row{display:flex;align-items:center;gap:10px;margin-bottom:12px}
.stars{color:var(--star);font-size:17px}.count{font-size:12px;color:var(--text-dim)}
.actions{display:flex;gap:8px}
.btn-wishlist{background:var(--glass);backdrop-filter:blur(10px);border:1px solid var(--border);color:var(--text);font-weight:500;padding:8px 20px;border-radius:50px;font-size:13px;cursor:pointer;font-family:var(--font);transition:.3s}
.btn-wishlist:hover,.btn-wishlist.active{background:var(--accent);color:#fff}
.detail-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ds{background:var(--bg-card);border-radius:10px;padding:16px;border:1px solid var(--border-light)}
.ds.full{grid-column:1/-1}.ds h3{font-size:14px;font-weight:600;margin-bottom:8px}
.it{width:100%}.it td{padding:4px 0;font-size:12px}.it td:first-child{color:var(--text-dim);width:55px}
.gt{font-size:10px;padding:3px 8px;border-radius:100px;background:var(--accent-bg);color:var(--accent);margin-right:4px}
.cast-scroll{display:flex;gap:10px;overflow-x:auto}.cast-item{text-align:center;flex-shrink:0;width:62px}
.avatar-img{width:44px;height:44px;border-radius:50%;object-fit:cover}
.avatar-fb{width:44px;height:44px;border-radius:50%;background:linear-gradient(135deg,var(--accent),#FFA563);display:flex;align-items:center;justify-content:center;font-size:18px;color:#fff;margin:0 auto}
.name{font-size:10px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.role{font-size:9px;color:var(--text-muted)}
.ov{font-size:13px;line-height:1.7;color:var(--text-dim)}
.chart-bars{background:var(--input-bg);border-radius:6px;height:140px;display:flex;align-items:flex-end;justify-content:center;gap:8px;padding:14px}
.bar{width:32px;border-radius:4px 4px 0 0;background:linear-gradient(to top,var(--accent),#FFA563)}
.h-scroll{display:flex;gap:14px;overflow-x:auto}
.movie-card-sm{min-width:150px;flex-shrink:0;background:var(--bg-card);border-radius:10px;overflow:hidden;border:1px solid var(--border-light);cursor:pointer;transition:.25s}
.movie-card-sm:hover{transform:scale(1.02);box-shadow:var(--shadow-sm)}
.poster-sm{width:100%;aspect-ratio:2/3;object-fit:cover}
.poster-sm-fb{width:100%;aspect-ratio:2/3;display:flex;align-items:center;justify-content:center;font-size:38px;background:var(--input-bg)}
@media(max-width:1024px){.detail-grid{grid-template-columns:1fr}}
</style>

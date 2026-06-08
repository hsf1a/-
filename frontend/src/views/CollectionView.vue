<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useCollectionStore } from '@/stores/collection'

const router = useRouter()
const store = useCollectionStore()

const newListName = ref('')
const showNewDialog = ref(false)

function selectList(id: string) { store.activeListId = id }
function goMovie(id: number) { router.push(`/movie/${id}`) }
function createList() {
  if (newListName.value.trim()) { store.createList(newListName.value.trim()); newListName.value = ''; showNewDialog.value = false }
}
function exportCSV() {
  const csv = store.exportCSV(); if (!csv) return
  const blob = new Blob(['﻿' + csv], { type: 'text/csv;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a'); a.href = url; a.download = `清单_${new Date().toISOString().slice(0,10)}.csv`; a.click()
  URL.revokeObjectURL(url)
}

const avgRating = computed(() => {
  const ms = store.activeMovies; if (!ms.length) return '—'
  return (ms.reduce((s,m) => s + m.vote_average, 0) / ms.length).toFixed(1)
})
const topGenre = computed(() => {
  const gc: Record<string,number> = {}
  store.activeMovies.forEach(m => m.genres.forEach(g => { gc[g] = (gc[g]||0)+1 }))
  const top = Object.entries(gc).sort((a,b) => b[1]-a[1])[0]
  return top ? top[0] : '—'
})
</script>

<template>
  <div class="col-layout">
    <aside class="col-side">
      <h3>我的清单</h3>
      <div v-for="l in store.lists" :key="l.id" class="col-item" :class="{active:l.id===store.activeListId}" @click="selectList(l.id)">
        {{ l.name }} <span class="cnt">{{ l.movieIds.length }}</span>
      </div>
      <button class="add-btn" @click="showNewDialog=true">+ 新建清单</button>
    </aside>
    <div class="col-main">
      <div class="col-stats">
        <div class="col-stat"><div class="val">{{ store.activeMovies.length }}</div><div class="lbl">收藏电影</div></div>
        <div class="col-stat"><div class="val">{{ avgRating }}</div><div class="lbl">平均评分</div></div>
        <div class="col-stat"><div class="val">{{ topGenre }}</div><div class="lbl">最多类型</div></div>
        <div class="col-stat"><div class="val">—</div><div class="lbl">年代跨度</div></div>
      </div>
      <div class="col-bar">
        <strong>{{ store.activeList?.name || '未选择' }}</strong>
        <button class="btn-o" @click="exportCSV">📤 导出 CSV</button>
      </div>
      <div class="movie-grid">
        <div v-for="m in store.activeMovies" :key="m.id" class="movie-card" @click="goMovie(m.id)">
          <img v-if="m.poster_path" :src="'https://image.tmdb.org/t/p/w342'+m.poster_path" class="poster-img" />
          <div v-else class="poster">{{ m.title[0] }}</div>
          <div class="info"><div class="title">{{ m.title }}</div><div class="meta"><span class="rating">★ {{ m.vote_average?.toFixed(1) }}</span></div></div>
          <button class="rm-btn" @click.stop="store.removeMovie(m.id)">×</button>
        </div>
        <div v-if="!store.activeMovies.length" class="empty-state"><p>收藏列表为空</p></div>
      </div>
    </div>
  </div>

  <!-- New List Dialog -->
  <div v-if="showNewDialog" class="modal-overlay open" @click.self="showNewDialog=false">
    <div class="modal"><h3>新建清单</h3><input v-model="newListName" type="text" placeholder="输入清单名称" @keydown.enter="createList" /><div class="acts"><button class="btn-o" @click="showNewDialog=false">取消</button><button class="btn-p" @click="createList">创建</button></div></div>
  </div>
</template>

<style scoped>
.col-layout{display:flex;gap:14px}.col-side{width:200px;flex-shrink:0;background:var(--bg-card);border-radius:10px;padding:14px;border:1px solid var(--border-light);position:sticky;top:80px;align-self:flex-start}
.col-side h3{font-size:14px;font-weight:600;margin-bottom:10px}
.col-item{padding:8px 12px;border-radius:8px;font-size:12px;font-weight:500;display:flex;align-items:center;gap:6px;color:var(--text-dim);cursor:pointer;transition:.3s}
.col-item:hover{background:var(--hover-bg);color:var(--text)}.col-item.active{background:var(--accent-bg);color:var(--accent)}.cnt{font-size:10px;color:var(--text-muted);margin-left:auto}
.add-btn{width:100%;padding:8px;border-radius:8px;text-align:center;font-size:12px;font-weight:500;color:var(--accent);border:1px dashed var(--border);background:transparent;margin-top:8px;cursor:pointer;font-family:var(--font)}.add-btn:hover{background:var(--accent-bg)}
.col-main{flex:1}.col-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:12px}
.col-stat{background:var(--bg-card);border-radius:10px;padding:12px;text-align:center;border:1px solid var(--border-light)}.col-stat .val{font-size:18px;font-weight:600;color:var(--accent)}.col-stat .lbl{font-size:10px;color:var(--text-dim)}
.col-bar{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}
.movie-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.movie-card{position:relative;background:var(--bg-card);border-radius:10px;overflow:hidden;border:1px solid var(--border-light);cursor:pointer;transition:.25s}
.movie-card:hover{transform:scale(1.02)}.poster-img{width:100%;aspect-ratio:2/3;object-fit:cover}.poster{width:100%;aspect-ratio:2/3;display:flex;align-items:center;justify-content:center;font-size:42px;background:var(--input-bg)}
.info{padding:10px 12px 12px}.title{font-size:13px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.meta{font-size:11px;color:var(--text-dim)}.rating{color:var(--star);font-weight:600}
.rm-btn{position:absolute;top:6px;right:6px;background:rgba(0,0,0,.55);color:#fff;border:none;border-radius:50%;width:24px;height:24px;cursor:pointer;font-size:14px;line-height:1;font-family:var(--font)}.rm-btn:hover{background:rgba(220,50,50,.8)}
.empty-state{text-align:center;padding:40px;color:var(--text-muted);grid-column:1/-1}
.btn-o{padding:6px 14px;border-radius:50px;font-size:12px;background:transparent;border:1px solid var(--border);color:var(--text);cursor:pointer;font-family:var(--font)}.btn-p{padding:6px 14px;border-radius:50px;font-size:12px;background:var(--accent);color:#fff;border:none;cursor:pointer;font-family:var(--font)}
.modal-overlay{position:fixed;inset:0;z-index:200;display:flex;align-items:center;justify-content:center;background:rgba(0,0,0,.55);backdrop-filter:blur(4px)}.modal{background:var(--bg-surface);border-radius:14px;padding:22px;min-width:340px;box-shadow:0 0 20px rgba(0,0,0,.64)}.modal h3{font-size:14px;font-weight:600;margin-bottom:12px}.modal input{width:100%;padding:9px 12px;border-radius:8px;background:var(--input-bg);border:1px solid var(--border);color:var(--text);font-size:13px;outline:none;font-family:var(--font)}.acts{display:flex;gap:8px;justify-content:flex-end;margin-top:14px}
@media(max-width:1024px){.col-layout{flex-direction:column}.col-side{width:100%;position:static}.col-stats{grid-template-columns:repeat(2,1fr)}.movie-grid{grid-template-columns:repeat(3,1fr)}}
@media(max-width:640px){.movie-grid{grid-template-columns:repeat(2,1fr)}}
</style>

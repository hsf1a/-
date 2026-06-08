<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { fetchYearlyTrend, fetchGenreDistribution, fetchTopPeople } from '@/api/stats'
import type { YearlyTrendItem, GenreDistItem, PeopleRankItem } from '@/types'

const router = useRouter()
const trend = ref<YearlyTrendItem[]>([])
const genres = ref<GenreDistItem[]>([])
const directors = ref<PeopleRankItem[]>([])
const actors = ref<PeopleRankItem[]>([])

onMounted(async () => {
  try { const d = await fetchYearlyTrend(); trend.value = d.trend } catch {}
  try { const d = await fetchGenreDistribution(); genres.value = d.distribution } catch {}
  try { const d = await fetchTopPeople('director'); directors.value = d.rankings } catch {}
  try { const d = await fetchTopPeople('actor'); actors.value = d.rankings } catch {}
})
</script>

<template>
  <h2 style="font-size:18px;font-weight:600;margin-bottom:14px">数据分析看板</h2>
  <div class="dash-grid">
    <div class="dash-card full">
      <h3>年度佳片趋势</h3><div class="sub">近 30 年上线电影数量变化</div>
      <div class="ybars">
        <div v-for="t in trend" :key="t.year" class="yb" :title="`${t.year}: ${t.count} 部`">
          <div class="fill" :style="{height: Math.max(2,Math.min(100,t.count/20000*100))+'%'}" />
          <span style="font-size:8px;color:var(--text-muted);writing-mode:vertical-rl;margin-top:3px">{{ String(t.year).slice(2) }}</span>
        </div>
      </div>
    </div>
    <div class="dash-card">
      <h3>类型分布</h3><div class="sub">基于样本统计</div>
      <div class="bc">
        <div v-for="g in genres.slice(0,8)" :key="g.genre_id" class="r" style="cursor:pointer" @click="router.push({path:'/discover',query:{with_genres:g.genre_name}})">
          <span class="rn">{{ g.genre_name }}</span><div class="rt"><div class="rf" :style="{width:Math.max(2,g.count/Math.max(...genres.map(x=>x.count))*100)+'%'}" /></div><span class="rv">{{ g.count }}</span>
        </div>
      </div>
    </div>
    <div class="dash-card">
      <h3>导演作品 Top 10</h3><div class="sub">按作品数量</div>
      <div class="bc">
        <div v-for="d in directors" :key="d.id" class="r" style="cursor:pointer">
          <span class="rn">{{ d.name }}</span><div class="rt"><div class="rf" :style="{width:Math.max(2,d.movie_count/Math.max(...directors.map(x=>x.movie_count))*100)+'%'}" /></div><span class="rv">{{ d.movie_count }}部</span>
        </div>
      </div>
    </div>
    <div class="dash-card">
      <h3>演员参演 Top 10</h3><div class="sub">按参演数量</div>
      <div class="bc">
        <div v-for="a in actors" :key="a.id" class="r" style="cursor:pointer">
          <span class="rn">{{ a.name }}</span><div class="rt"><div class="rf" :style="{width:Math.max(2,a.movie_count/Math.max(...actors.map(x=>x.movie_count))*100)+'%'}" /></div><span class="rv">{{ a.movie_count }}部</span>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.dash-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}.dash-card{background:var(--bg-card);border-radius:10px;padding:16px;border:1px solid var(--border-light)}.dash-card.full{grid-column:1/-1}
.dash-card h3{font-size:14px;font-weight:600}.sub{font-size:11px;color:var(--text-dim);margin-bottom:12px}
.ybars{display:flex;align-items:flex-end;gap:2px;height:140px;padding:0 6px}.yb{flex:1;text-align:center;cursor:pointer;min-width:4px}
.fill{width:100%;border-radius:2px 2px 0 0;background:linear-gradient(to top,var(--accent),#FFA563);transition:opacity .2s}.yb:hover .fill{opacity:.7}
.bc{display:flex;flex-direction:column;gap:7px}.r{display:flex;align-items:center;gap:6px}
.rn{width:70px;text-align:right;font-size:11px;color:var(--text-dim);flex-shrink:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rt{flex:1;height:16px;background:var(--input-bg);border-radius:4px;overflow:hidden}
.rf{height:100%;border-radius:4px;background:linear-gradient(to right,var(--accent),#FFA563);transition:width .5s}
.rv{width:36px;font-size:11px;color:var(--text-dim);flex-shrink:0}
@media(max-width:1024px){.dash-grid{grid-template-columns:1fr}}
</style>

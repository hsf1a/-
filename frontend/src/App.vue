<script setup lang="ts">
import { ref, onMounted, onUnmounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useMovieStore } from '@/stores/movie'

const router = useRouter()
const route = useRoute()
const movieStore = useMovieStore()

const globalSearch = ref('')
const showScrollTop = ref(false)

const navItems = [
  { path: '/', label: '首页' },
  { path: '/discover', label: '发现电影' },
  { path: '/dashboard', label: '数据看板' },
  { path: '/collection', label: '我的收藏' },
]

function isActive(path: string) {
  if (path === '/') return route.path === '/'
  return route.path.startsWith(path)
}
function go(path: string) { router.push(path) }

function toggleTheme() {
  const h = document.documentElement
  const cur = h.getAttribute('data-theme') || 'dark'
  const next = cur === 'dark' ? 'light' : 'dark'
  h.setAttribute('data-theme', next)
  localStorage.setItem('yingmi-theme', next)
}

function doSearch() {
  movieStore.setSearch(globalSearch.value)
  if (route.path !== '/discover') router.push('/discover')
}

function onScroll() { showScrollTop.value = window.scrollY > 400 }

onMounted(() => {
  const saved = localStorage.getItem('yingmi-theme') || 'dark'
  document.documentElement.setAttribute('data-theme', saved)
  window.addEventListener('scroll', onScroll)
  document.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'k') {
      e.preventDefault()
      ;(document.querySelector('.search-wrap input') as HTMLInputElement)?.focus()
    }
  })
})
onUnmounted(() => { window.removeEventListener('scroll', onScroll) })
</script>

<template>
  <div class="app-shell">
    <!-- Top Nav -->
    <nav class="topnav">
      <div class="topnav-left" @click="go('/')">
        <span class="logo-icon">🎬</span>
        <span class="logo-text">影觅</span>
      </div>
      <div class="topnav-center">
        <button
          v-for="item in navItems"
          :key="item.path"
          :class="{ active: isActive(item.path) }"
          @click="go(item.path)"
        >
          {{ item.label }}
        </button>
      </div>
      <div class="topnav-right">
        <button class="theme-btn" @click="toggleTheme">🌙</button>
      </div>
    </nav>

    <!-- Page -->
    <main class="main-content">
      <router-view />
    </main>

    <!-- Bottom Bar -->
    <div class="bottom-bar">
      <div class="search-wrap">
        <span class="search-icon">🔍</span>
        <input v-model="globalSearch" type="text" placeholder="搜索电影..." @keydown.enter="doSearch" />
      </div>
      <span class="divider" />
      <button class="chip" :class="{ active: movieStore.filters.genres.length }">类型</button>
      <button class="chip">年份</button>
      <button class="chip">评分</button>
      <span class="divider" />
      <select v-model="movieStore.filters.sortBy">
        <option value="popularity.desc">热度</option>
        <option value="vote_average.desc">评分</option>
        <option value="primary_release_date.desc">最新</option>
        <option value="revenue.desc">票房</option>
      </select>
      <button class="btn-go" @click="doSearch">▶</button>
    </div>

    <!-- Scroll Top -->
    <button class="scroll-top" :class="{ visible: showScrollTop }" @click="window.scrollTo({top:0,behavior:'smooth'})">🚀</button>
  </div>
</template>

<style>
/* Variables */
:root { --font: -apple-system, Arial, Helvetica, sans-serif; --radius-pill: 300px; --radius-nav: 50px; --radius-card: 10px; }
[data-theme="dark"] {
  --bg: #232222; --bg-card: rgba(40,40,44,.70); --glass: rgba(53,53,53,.12); --glass-strong: rgba(64,63,63,.33);
  --text: #FFF; --text-dim: hsla(0,0%,100%,.65); --text-muted: hsla(0,0%,100%,.40);
  --accent: #EE8145; --accent-bg: rgba(238,129,69,.10); --star: #F0C040;
  --border: rgba(255,255,255,.08); --border-light: rgba(255,255,255,.05);
  --shadow-nav: 0 0 20px rgba(0,0,0,.64); --shadow-sm: 0 0 10px rgba(0,0,0,.4);
  --input-bg: rgba(255,255,255,.05); --hover-bg: rgba(255,255,255,.08); --tab-active-bg: rgba(0,0,0,.75);
}
[data-theme="light"] {
  --bg: #d7dcde; --bg-card: rgba(255,255,255,.65); --glass: rgba(0,0,0,.04); --glass-strong: rgba(0,0,0,.06);
  --text: #2c3e50; --text-dim: rgba(0,0,0,.55); --text-muted: rgba(0,0,0,.35);
  --accent: #C8751A; --accent-bg: rgba(200,117,26,.08); --star: #B8860B;
  --border: rgba(0,0,0,.08); --border-light: rgba(0,0,0,.04);
  --shadow-nav: 0 0 20px rgba(0,0,0,.15); --shadow-sm: 0 0 10px rgba(0,0,0,.06);
  --input-bg: rgba(0,0,0,.03); --hover-bg: rgba(0,0,0,.04); --tab-active-bg: rgba(255,255,255,.9);
}
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0 }
html { scroll-behavior: smooth }
body { font-family: var(--font); background: var(--bg); color: var(--text); min-height: 100vh; overflow-x: hidden; font-size: 14px; line-height: 1.5; transition: background 0.4s, color 0.4s }
::-webkit-scrollbar { width: 0; height: 0 }
.app-shell { min-height: 100vh }

/* Top Nav */
.topnav { position: sticky; top: 12px; z-index: 110; margin: 4px auto 0; max-width: 1000px; padding: 4px 6px; display: flex; align-items: center; background: var(--glass); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); border-radius: var(--radius-nav); box-shadow: var(--shadow-nav); height: 48px }
.topnav-left { display: flex; align-items: center; gap: 6px; padding-left: 10px; cursor: pointer; flex-shrink: 0 }
.logo-icon { width: 34px; height: 34px; border-radius: 10px; background: linear-gradient(135deg, var(--accent), #FFA563); display: flex; align-items: center; justify-content: center; font-size: 17px }
.logo-text { font-size: 20px; font-weight: 700; white-space: nowrap }
.topnav-center { display: flex; align-items: center; justify-content: center; flex: 1; height: 100%; gap: 2px }
.topnav-center button { display: flex; align-items: center; height: 36px; padding: 0 18px; border-radius: var(--radius-nav); font-size: 14px; font-weight: 500; color: var(--text-dim); cursor: pointer; border: none; background: none; font-family: var(--font); white-space: nowrap; transition: color 0.3s, background-color 0.35s }
.topnav-center button:hover { color: var(--text) }
.topnav-center button.active { color: var(--text); background: var(--tab-active-bg); box-shadow: 0 0 10px rgba(0,0,0,.5) }
.topnav-right { display: flex; align-items: center; gap: 10px; padding-right: 10px; flex-shrink: 0 }
.theme-btn { width: 34px; height: 34px; border-radius: 50%; border: none; background: var(--hover-bg); display: flex; align-items: center; justify-content: center; font-size: 16px; cursor: pointer; color: var(--text) }
.theme-btn:hover { background: var(--accent-bg) }

/* Main */
.main-content { max-width: 1200px; margin: 0 auto; padding: 18px 16px 130px }

/* Bottom */
.bottom-bar { position: fixed; bottom: 5vh; left: 50%; transform: translateX(-50%); z-index: 1000; display: flex; align-items: center; gap: 4px; background: var(--glass-strong); backdrop-filter: blur(15px); -webkit-backdrop-filter: blur(15px); border-radius: var(--radius-pill); box-shadow: 0 0 20px rgba(0,0,0,.64); padding: 3px 8px; height: 44px; max-width: calc(100vw - 32px) }
.search-wrap { display: flex; align-items: center; gap: 4px; padding: 0 10px }
.search-wrap input { width: 200px; background: none; border: none; padding: 8px 0; font-size: 14px; color: var(--text); outline: none; font-family: var(--font) }
.search-wrap input::placeholder { color: var(--text-muted) }
.search-icon { font-size: 16px; color: var(--text-muted) }
.divider { width: 1px; height: 20px; background: var(--border); margin: 0 4px; flex-shrink: 0 }
.bottom-bar .chip { padding: 5px 12px; border-radius: var(--radius-pill); font-size: 12px; font-weight: 500; background: transparent; border: 1px solid var(--border); color: var(--text-dim); cursor: pointer; font-family: var(--font); white-space: nowrap; transition: 0.3s ease }
.bottom-bar .chip:hover, .bottom-bar .chip.active { color: var(--text); background: var(--hover-bg) }
.bottom-bar select { padding: 5px 10px; border-radius: var(--radius-pill); font-size: 12px; font-weight: 500; background: transparent; border: 1px solid var(--border); color: var(--text-dim); cursor: pointer; font-family: var(--font); outline: none }
.btn-go { width: 34px; height: 34px; border-radius: 50%; border: none; background: var(--accent); color: #fff; font-size: 15px; cursor: pointer; display: flex; align-items: center; justify-content: center; flex-shrink: 0; transition: 0.3s ease }
.btn-go:hover { transform: scale(1.08) }

/* Scroll Top */
.scroll-top { position: fixed; bottom: 130px; right: 20px; z-index: 90; width: 40px; height: 40px; border-radius: 50%; background: var(--glass-strong); backdrop-filter: blur(12px); border: none; display: flex; align-items: center; justify-content: center; font-size: 18px; color: var(--text-dim); cursor: pointer; opacity: 0; pointer-events: none; transition: 0.3s ease; box-shadow: 0 0 16px rgba(0,0,0,.3) }
.scroll-top.visible { opacity: 1; pointer-events: auto }
.scroll-top:hover { color: var(--accent); transform: translateY(-2px) }
</style>

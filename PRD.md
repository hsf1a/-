# 影觅 · 产品需求文档 (PRD)

> **版本**：v1.0
> **更新日期**：2026-05-22
> **状态**：待开发

---

## 目录

1. [产品概述](#1-产品概述)
2. [用户画像与场景](#2-用户画像与场景)
3. [功能规格](#3-功能规格)
4. [页面设计](#4-页面设计)
5. [API 接口设计](#5-api-接口设计)
6. [数据模型](#6-数据模型)
7. [技术架构](#7-技术架构)
8. [推荐算法设计](#8-推荐算法设计)
9. [开发计划](#9-开发计划)

---

## 1. 产品概述

### 1.1 产品定位

影觅是一款**电影发现与数据分析工具**。核心解决两个问题：

- **发现**：在海量片库中快速定位符合个人口味的高品质电影
- **洞察**：通过数据可视化揭示电影行业的趋势与规律

同时作为个人能力的**作品展示**，体现前端工程、数据科学和产品思维的综合素质。

### 1.2 目标用户

| 用户类型 | 特征 | 核心诉求 |
|----------|------|----------|
| 电影爱好者 | 观影频繁，有明确类型偏好 | 精准筛选，省去漫无目的浏览的时间 |
| 求职者（开发者本人） | 需要展示综合能力 | 用项目证明前端 + 数据科学 + 产品能力 |
| 收藏管理者 | 收藏散落各处 | 集中管理观影意愿，形成自我认知 |

### 1.3 核心指标

- TMDB API 调用量控制（通过缓存减少重复请求）
- 筛选到详情页的转化路径 ≤ 3 步
- 收藏清单管理操作 ≤ 2 步完成添加/移除

### 1.4 关键决策

| 决策项 | 选择 | 理由 |
|--------|------|------|
| 账号系统 | **不做** | 初期聚焦功能完整性，localStorage 零隐私成本 |
| 部署环境 | **本地开发** | 面试展示用，无需服务器成本 |
| UI 组件库 | **Element Plus** | Vue 3 生态最成熟，文档中文友好 |
| 图表库 | **ECharts** | 功能最全，适合数据看板复杂图表需求 |
| 开发节奏 | **全部功能一次性交付** | 需求明确，无外部依赖，可并行开发 |

---

## 2. 用户画像与场景

### 2.1 场景一："周五晚上想看部高分科幻片"

**用户**：小李，电影爱好者，类型偏好明确

**痛点**：漫无目的地刷流媒体，决策成本高

**操作流程**：

```
首页 → 点击"科幻"类型标签 → 筛选面板自动打开
     → 设置评分 ≥ 7.5，年份选近 10 年
     → 排序切换为"评分降序"
     → 浏览结果卡片，看到《星际穿越》《沙丘》等
     → 点击《沙丘》→ 进入详情页
     → 查看简介、评分分布、相似推荐
     → 点击"想看"按钮 → 加入收藏清单"周末待看"
```

**体验目标**：从打开首页到完成收藏，不超过 2 分钟。

### 2.2 场景二："面试官想看我如何从数据中挖掘故事"

**用户**：你（求职者）

**痛点**：需要体现数据科学思维 + 前端实现能力

**操作流程**：

```
数据看板页 → 展示"年度佳片趋势图"
           → 口头解读："2010 年出现作品高峰，可能与流媒体投资爆发有关"
           → 展示"类型分布饼图"
           → 口头解读："喜剧数量多但高分占比少，纪录片平均分反而更高"
           → 面试官追问推荐算法
           → 进入详情页展示相似推荐
           → 解释："后端基于导演一致性 + 类型相似度的协同过滤"
```

**体验目标**：每个图表都有可点击的交互入口，展示从宏观趋势到微观细节的数据下钻能力。

### 2.3 场景三："整理自己的精神食粮"

**用户**：小王，收藏分散在各平台

**痛点**：微信/微博/浏览器书签四处散落，想找时总找不到

**操作流程**：

```
发现页 → 搜索电影名称 → 点击"已看/想看"按钮添加收藏
个人收藏页 → 新建清单"豆瓣 Top 250 补完计划"
          → 批量添加电影
          → 查看清单统计（总数、均分、类型标签）
          → 打开"我的观影报告"雷达图 → 发现自己最爱犯罪悬疑
          → 导出清单为 CSV → 发给朋友求推荐
```

**体验目标**：收藏管理在任何页面都能一键完成，清单切换流畅无卡顿。

---

## 3. 功能规格

### 3.1 电影发现与搜索

#### 3.1.1 关键词搜索

| 属性 | 说明 |
|------|------|
| **触发方式** | 首页搜索框输入 + Enter / 点击搜索按钮 |
| **匹配范围** | 片名（title）、原始片名（original_title）、剧情简介（overview 部分匹配） |
| **后端接口** | `GET /api/search?q={keyword}&page={n}` → 调用 TMDB `/search/movie` |
| **防抖处理** | 输入停止 300ms 后自动触发联想建议（不做实时搜索，避免 API 浪费） |
| **空状态** | 无结果时显示"未找到相关电影，试试其他关键词" |

**使用方式**：
1. 在首页顶部搜索框输入关键词（中文或英文）
2. 按 Enter 或点击搜索图标
3. 跳转到发现页，结果列表展示匹配电影
4. 可在结果页叠加筛选条件进一步缩小范围

**实现要点**：
- 前端：`el-input` + 防抖 300ms + `useRouter` 跳转，将 query 参数带在 URL 上
- 后端：FastAPI `/api/search` 参数透传给 TMDB `/search/movie`，返回包含分页信息的 JSON
- 缓存：同一 keyword + page 组合缓存 15 分钟

#### 3.1.2 多条件复合筛选

| 筛选项 | 组件 | 取值 | 后端参数 |
|--------|------|------|----------|
| 类型 | `el-select` 多选 | 动作、冒险、喜剧、犯罪、纪录片、剧情、家庭、奇幻、历史、恐怖、音乐、悬疑、爱情、科幻、惊悚、战争、西部、动画 | `with_genres`（逗号分隔 ID） |
| 年份区间 | `el-date-picker` 年份范围 | 1900 ~ 当年 | `primary_release_date.gte` / `primary_release_date.lte` |
| 最低评分 | `el-slider` | 0 ~ 10，步长 0.5 | `vote_average.gte` |
| 语言 | `el-select` 单选 | 原语、英语、中文、日语、韩语、法语、其他 | `with_original_language` |
| 排序 | `el-select` 单选 | 热度降序、评分降序、上映日期降序、票房降序 | `sort_by` |

**使用方式**：
1. 进入发现页，左侧/顶部显示筛选面板
2. 每个筛选项修改后自动触发查询（300ms debounce）
3. URL query 参数实时同步筛选状态（支持分享链接）
4. 点击"重置"按钮清空所有筛选

**实现要点**：
- 前端：筛选状态存入 Pinia store，URL query 通过 `watch` 双向同步
- 后端：`GET /api/discover?with_genres=28,12&vote_average.gte=7&sort_by=vote_average.desc&page=1`
- TMDB genre ID 映射表硬编码在后端常量中
- 类型多选的值是 genre name，后端负责将 name 转为 TMDB genre ID

#### 3.1.3 排序切换

| 排序选项 | 后端参数值 | 说明 |
|----------|-----------|------|
| 热度降序（默认） | `popularity.desc` | TMDB 综合热度指标 |
| 评分降序 | `vote_average.desc` | 按平均评分从高到低 |
| 最新上映 | `primary_release_date.desc` | 按上映日期从近到远 |
| 票房降序 | `revenue.desc` | 按票房收入从高到低 |

**使用方式**：在发现页顶部的排序下拉框中切换，结果列表即时刷新。

#### 3.1.4 分页加载

**使用方式**：发现页底部显示分页组件，用户可点击页码或使用上一页/下一页按钮。同时支持 URL 参数 `?page=3` 直接跳转到指定页。

**实现要点**：
- 前端：Element Plus `el-pagination` 组件，每页 20 条
- TMDB 限制最多返回 500 页（10000 条），前端在 500 页时显示"已达到最大浏览范围"
- 后端：透传 TMDB 的 `page` 和 `total_pages`，返回格式：

```json
{
  "page": 1,
  "total_pages": 25,
  "total_results": 500,
  "results": [...]
}
```

---

### 3.2 电影详情沉浸

#### 3.2.1 顶部 Hero 区域

**展示内容**：
- 全宽背景海报（使用 TMDB `backdrop_path`，尺寸 w1280）
- 海报浮层毛玻璃效果，显示：
  - 电影名称 + 发行年份
  - 标语（tagline，斜体）
  - 平均评分（星级 + 数字）+ 投票人数

**使用方式**：进入详情页即展示，背景图懒加载。

**实现要点**：
- `backdrop_path` 为 null 时使用纯色渐变背景
- 星级用 `el-rate` 组件的只读模式，满分 10 分折算为 5 星
- 图片 URL 拼接：`https://image.tmdb.org/t/p/w1280{backdrop_path}`

#### 3.2.2 基本信息区

**展示字段**：

| 字段 | 数据来源 | 展示形式 |
|------|----------|----------|
| 导演 | `credits.crew` 中 `job=Director` | 文字链接（点击触发搜索） |
| 编剧 | `credits.crew` 中 `department=Writing` | 文字（最多展示 3 人） |
| 主演 | `credits.cast` 前 10 位 | 头像 + 角色名 + 演员名，横向滚动 |
| 类型 | `genres` | `el-tag` 标签组 |
| 时长 | `runtime` | 格式化为 `Xh XXmin` |
| 上映日期 | `release_date` | 格式化为 `YYYY年MM月DD日` |
| 语言 | `original_language` | 显示语言中文名 |

**使用方式**：页面中部信息卡片，主演可横向滑动。

**实现要点**：
- 演员头像路径：`https://image.tmdb.org/t/p/w185{profile_path}`，无头像时显示默认占位图
- 导演/演员名点击后跳转到发现页并执行该人名搜索

#### 3.2.3 剧情简介

**使用方式**：
- 默认展示前 200 字，超出时显示"展开"按钮
- 点击"展开"后显示全文，按钮变为"收起"
- 无剧情时显示"暂无简介"

**实现要点**：前端纯 CSS + JS 控制，无需后端参与。

#### 3.2.4 评分分布模拟

**使用方式**：在详情页展示一个柱状图，模拟该电影在豆瓣的 1-5 星评分分布。X 轴为星级（1-5 星），Y 轴为投票人数比例。

**实现要点**：
- 使用 ECharts 柱状图，数据由后端计算生成
- 生成算法：以 TMDB 的 `vote_average` 为均值，以 `vote_count / 100` 近似样本量，生成一个符合正态分布的评分曲线，然后映射到 1-5 星
- 接口：`GET /api/movie/{movie_id}/rating-distribution`
- 返回格式：

```json
{
  "stars": [1, 2, 3, 4, 5],
  "counts": [120, 340, 890, 2100, 1600],
  "percentages": [2.4, 6.7, 17.6, 41.7, 31.6]
}
```

#### 3.2.5 预告片/海报墙

**使用方式**：
- 如果电影有视频资源（`videos.results` 不为空），在详情页嵌入 YouTube 播放器
- 没有视频时展示横向滚动的海报墙（使用 `images.backdrops` 前 10 张）

**实现要点**：
- 获取视频 key：`GET /api/movie/{movie_id}/videos`
- 前端使用 `<iframe>` 嵌入 YouTube：`https://www.youtube.com/embed/{key}`
- 视频区域默认折叠，点击"观看预告片"按钮展开

#### 3.2.6 相似电影推荐

**使用方式**：详情页底部展示 5 部相似电影，以横向可滚动的卡片形式呈现。每张卡片包含海报、片名、评分。点击卡片跳转到对应详情页。

**实现要点**：
- 接口：`GET /api/movie/{movie_id}/similar`
- 不调用 TMDB 的 `/similar`，而是使用**自定义推荐算法**（详见第 8 章）
- 相似度计算考虑：导演一致 > 类型重叠 > 评分相近 > 同一年代
- 推荐卡片支持横向滚动（使用 Element Plus `el-scrollbar` 或原生 CSS `overflow-x: auto`）

---

### 3.3 个人收藏与清单

#### 3.3.1 添加收藏

**使用方式**：
- 在电影详情页，点击"想看"按钮 → 弹出清单选择对话框
- 用户选择目标清单（或新建清单），电影即加入该清单
- "想看"按钮变为"已收藏"状态（实心图标）
- 在发现页卡片上 hover 时，显示快速收藏按钮（一键加入默认清单）

**实现要点**：
- 前端：Pinia store 管理收藏状态，数据持久化到 localStorage
- 同一电影可在多个清单中
- 收藏/取消收藏操作即时响应，无需网络请求
- 数据模型参考第 6 章

#### 3.3.2 清单管理

**使用方式**：
- 进入个人收藏页，左侧显示所有自定义清单
- 点击"新建清单"，输入清单名称（如"科幻必看"），创建空清单
- 右键清单名称 → 重命名 / 删除（删除前确认）
- 点选某个清单，右侧网格显示该清单内所有电影
- 电影卡片右上角有移除按钮（×），点击即从清单移除
- 拖拽电影卡片可在清单间移动（可选，后期优化）

**实现要点**：
- 每个清单有唯一 ID（UUID），名称可重复
- 清单按创建时间排序
- 删除清单时一并删除清单内所有收藏关联

#### 3.3.3 清单统计

**使用方式**：选中清单后，顶部统计卡片展示：

- 电影总数
- 平均评分
- 类型标签分布（出现最多的 3 个类型 tag）
- 年代跨度（最早 ~ 最新）

**实现要点**：统计值由前端根据清单内电影的元数据实时计算，元数据在收藏时一并存储。

#### 3.3.4 数据导出/导入

**使用方式**：
- 导出：在清单页点击"导出 CSV"，浏览器下载 `清单名_日期.csv`
- 导入：点击"导入"，选择之前导出的 CSV 文件，解析后合并到当前清单

**CSV 格式**：
```
movie_id,title,release_date,vote_average,genres,added_at
27205,Inception,2010-07-15,8.4,"动作,科幻,惊悚",2026-05-22T10:30:00Z
```

**实现要点**：
- 导出：读取 localStorage 中清单数据，前端拼接 CSV 字符串，使用 `Blob` + `<a download>` 触发下载
- 导入：使用 `el-upload` 或原生 `<input type="file">` 读取文件，前端解析 CSV 并写入 store → localStorage
- 导入时去重：如果 movie_id 已存在则跳过，给出重复数量提示

---

### 3.4 数据分析看板

#### 3.4.1 年度佳片趋势

**图表类型**：ECharts 折线图

**数据维度**：
- X 轴：年份（默认近 30 年）
- Y 轴：当年上线电影数量
- 可切换：全球 / 美国 / 中国 / 日本 / 韩国

**使用方式**：
1. 进入数据看板页，折线图为第一张图表
2. 顶部有地区切换下拉框，切换后图表数据重新加载
3. 鼠标悬停某年份，tooltip 显示具体数量
4. 点击某年份柱子 → 弹出该年电影列表（Top 20 按评分排序）

**实现要点**：
- 接口：`GET /api/stats/yearly-trend?region={region_code}`
- 后端调用 TMDB `/discover/movie` 按年份范围 + 地区参数聚合
- 为避免一次性拉取 30 年数据，后端实际取每个年份的 `total_results` 字段（TMDB 返回的 count），无需遍历每页
- 点击年份时的电影列表弹框使用 `el-dialog` + 20 条懒加载卡片

#### 3.4.2 类型分布饼图

**图表类型**：ECharts 玫瑰饼图（南丁格尔图）

**数据维度**：
- 扇形：电影类型
- 半径大小：该类型在样本中的数量
- 颜色深浅：该类型电影的平均评分

**使用方式**：
1. 饼图展示全局热门电影的类型分布
2. 点击某个类型扇区 → 跳转到发现页并自动勾选该类型筛选
3. legend 图例可点击切换扇区显隐

**实现要点**：
- 接口：`GET /api/stats/genre-distribution`
- 后端取 TMDB `/discover/movie` 不带筛选时的 `total_results`，按 genre 分别统计
- 获取平均评分需要采样（取每个 genre 前 40 部，计算均值），避免 40+ 次 API 调用，一次请求最多取 500 条（25 页）进行采样
- 缓存 30 分钟

#### 3.4.3 导演/演员排行榜

**图表类型**：ECharts 横向柱状图

**数据维度**：
- Y 轴：导演/演员名字
- X 轴：作品数量 或 作品平均评分
- Top 10

**使用方式**：
1. 看板中部展示两个 Tab 切换：导演榜 / 演员榜
2. 导演榜默认按作品数量降序
3. 演员榜按参演作品数量降序
4. 点击某个柱子 → 弹框显示该导演/演员的作品列表

**实现要点**：
- 这是一个近似方案 —— TMDB 没有直接的排行榜接口
- 后端取近 5 年热门电影（前 200 部），提取导演/演员及其作品列表，聚合排名
- 接口：`GET /api/stats/top-people?type=director|actor&limit=10`
- 数据预处理在后端进行，结果缓存 1 小时
- 点击弹框：调用 `GET /api/person/{person_id}/movies` 获取该人物作品

#### 3.4.4 我的观影报告（可选功能）

**图表类型**：ECharts 雷达图

**数据维度**：
- 多边形顶点：电影类型
- 半径：该类型在用户收藏中的占比
- 对比虚线：全站该类型的平均占比（仅示意）

**使用方式**：
1. 个人收藏页底部展示雷达图
2. 仅当用户收藏了 ≥ 5 部电影时才显示（否则提示"收藏更多电影后解锁"）
3. 静态展示，不需要交互

**实现要点**：
- 纯前端计算：读取 localStorage 中所有收藏电影的类型标签，统计频次
- 使用 ECharts 雷达图

---

### 3.5 后端数据服务

#### 3.5.1 TMDB API 代理

**目的**：隐藏 API Key，统一管理请求，添加缓存层

**实现方式**：
- FastAPI 作为中间层，所有前端请求指向 `localhost:8000/api/*`
- API Key 存储在服务器环境变量 `.env` 中，对前端不可见
- 请求链路：`Vue → FastAPI → TMDB API → FastAPI → Vue`

#### 3.5.2 缓存策略

| 数据类型 | 缓存时长 | 缓存键 | 说明 |
|----------|----------|--------|------|
| 热门电影列表 | 15 分钟 | `trending:{time_window}` | TMDB trending 每小时变化不大 |
| 发现页筛选结果 | 10 分钟 | `discover:{query_string}` | 按 query string hash |
| 电影详情 | 30 分钟 | `movie:{movie_id}` | 电影元数据稳定 |
| 统计聚合 | 30 分钟 | `stats:{endpoint}:{params}` | 聚合计算成本高 |
| 搜索结果 | 15 分钟 | `search:{keyword}:{page}` | 新片可能需要实时 |

**实现方式**：
- 初期使用 Python `dict` + 时间戳（简单，零依赖）
- 后续可升级为 Redis
- 缓存失效策略：TTL 过期自动清除

**使用方式**：对用户透明，后端自动处理。用户感受到的是更快的加载速度。

#### 3.5.3 速率限制

TMDB API 免费版速率限制约 50 req/s。后端实现简单令牌桶：

- 每秒最多 40 个请求发往 TMDB
- 超出限制时返回 HTTP 429，前端显示"请求过于频繁，请稍候再试"
- 使用 Python `asyncio` + `time` 实现

---

## 4. 页面设计

### 4.1 首页 `GET /`

```
┌─────────────────────────────────────────────────────┐
│  [Logo 影觅]                       [数据看板] 按钮    │
│                                                       │
│  ┌─────────────────────────────────────────────────┐ │
│  │  🔍  搜索电影、导演、演员...                     │ │
│  └─────────────────────────────────────────────────┘ │
│                                                       │
│  🔥 今日热门                                         │
│  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ → 滑动   │
│  │海报 │ │海报 │ │海报 │ │海报 │ │海报 │           │
│  │片名 │ │片名 │ │片名 │ │片名 │ │片名 │           │
│  │评分 │ │评分 │ │评分 │ │评分 │ │评分 │           │
│  └─────┘ └─────┘ └─────┘ └─────┘ └─────┘           │
│                                                       │
│  🏷️ 类型速查                                        │
│  [动作] [喜剧] [科幻] [恐怖] [爱情]                  │
│  [动画] [悬疑] [犯罪] [战争] [纪录] ...             │
│                                                       │
│  ┌──────────────────────────┐                        │
│  │ 📊 已收录 128,563 部电影  │ → 点击进入数据看板    │
│  └──────────────────────────┘                        │
└─────────────────────────────────────────────────────┘
```

**路由**：`/`

**数据依赖**：
- 今日热门：`GET /api/trending?time_window=week`
- 已收录数量：`GET /api/stats/total-movies`

**交互说明**：
- 搜索框输入后按 Enter → 跳转 `/discover?q=xxx`
- 类型标签点击 → 跳转 `/discover?with_genres=xxx`
- 热门卡片点击 → 跳转 `/movie/{movie_id}`
- 数据统计卡片点击 → 跳转 `/dashboard`

### 4.2 发现页 `GET /discover`

```
┌─────────────────────────────────────────────────────┐
│  ← 返回首页                                         │
│                                                       │
│  筛选面板（左侧 280px）                               │
│  ┌──────────────────┐                                │
│  │ 类型             │  结果区域（右侧自适应）         │
│  │ [多选下拉框]     │  ┌──────┐┌──────┐┌──────┐   │
│  │                  │  │ 海报  ││ 海报  ││ 海报  │   │
│  │ 年份             │  │ 星际  ││ 沙丘  ││ 盗梦  │   │
│  │ [2020] ~ [2026]  │  │ 穿越  ││ 8.7★ ││ 空间  │   │
│  │                  │  │ 8.8★ ││       ││ 8.8★ │   │
│  │ 最低评分         │  └──────┘└──────┘└──────┘   │
│  │ [━━●━━━━━] 7.0  │  ┌──────┐┌──────┐┌──────┐   │
│  │                  │  │ ...  ││ ...  ││ ...  │   │
│  │ 语言             │  │      ││      ││      │   │
│  │ [原语 ▼]         │  └──────┘└──────┘└──────┘   │
│  │                  │                                │
│  │ 排序             │  ◀ 1 2 3 ... 25 ▶            │
│  │ [评分降序 ▼]     │                                │
│  │                  │                                │
│  │ [重置筛选]       │                                │
│  └──────────────────┘                                │
└─────────────────────────────────────────────────────┘
```

**路由**：`/discover?q=&with_genres=&year_from=&year_to=&vote_avg_min=&language=&sort_by=&page=`

**数据依赖**：
- 有 `q` → `GET /api/search?q=xxx&page=n`
- 无 `q` → `GET /api/discover?with_genres=...&page=n`

**交互说明**：
- 筛选条件变更 → URL query 更新 + 结果列表重新加载
- 卡片点击 → 跳转 `/movie/{movie_id}`
- hover 卡片显示快速收藏按钮

### 4.3 电影详情页 `GET /movie/:id`

```
┌─────────────────────────────────────────────────────┐
│  ████████████████████████████████████████████████████ │
│  ██         背景大图 (backdrop)                 ████ │
│  ██                                             ████ │
│  ██   ┌─────────────────────────────────┐       ████ │
│  ██   │ 星际穿越  (2014)                 │       ████ │
│  ██   │ "爱是唯一可以超越时空的事物"      │       ████ │
│  ██   │ ★★★★★ 8.8  (18,234 人评价)      │       ████ │
│  ██   │ [❤ 想看]                         │       ████ │
│  ██   └─────────────────────────────────┘       ████ │
│  ████████████████████████████████████████████████████ │
│                                                       │
│  基本信息                                             │
│  ┌─────────────────────────────────────────────────┐ │
│  │ 导演：克里斯托弗·诺兰   编剧：乔纳森·诺兰...    │ │
│  │                                                 │ │
│  │ 主演：                                          │ │
│  │ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐            │ │
│  │ │头像│ │头像│ │头像│ │头像│ │头像│  → 滑动     │ │
│  │ │马修│ │安妮│ │杰西│ │麦肯│ │马特│            │ │
│  │ └────┘ └────┘ └────┘ └────┘ └────┘            │ │
│  │                                                 │ │
│  │ [科幻] [冒险] [剧情]   169min   2014-11-06      │ │
│  │ 语言：英语                                       │ │
│  └─────────────────────────────────────────────────┘ │
│                                                       │
│  剧情简介                          [展开 ▼]          │
│  在不远的未来，地球气候剧烈变化...                    │
│                                                       │
│  评分分布 📊                                         │
│  ┌─────────────────────────────────────────────────┐ │
│  │ ██                                              │ │
│  │ ██ ██                                           │ │
│  │ ██ ██ ██    ██                                  │ │
│  │ ██ ██ ██ ██ ██ ██                              │ │
│  │ 1★ 2★ 3★ 4★ 5★                               │ │
│  └─────────────────────────────────────────────────┘ │
│                                                       │
│  🎬 预告片                            [展开 ▼]      │
│  ┌─────────────────────────────────────────────────┐ │
│  │         YouTube 播放器 iframe                   │ │
│  └─────────────────────────────────────────────────┘ │
│                                                       │
│  相似推荐                                            │
│  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ → 滑动  │
│  │海报 │ │海报 │ │海报 │ │海报 │ │海报 │          │
│  │片名 │ │片名 │ │片名 │ │片名 │ │片名 │          │
│  │评分 │ │评分 │ │评分 │ │评分 │ │评分 │          │
│  └─────┘ └─────┘ └─────┘ └─────┘ └─────┘          │
└─────────────────────────────────────────────────────┘
```

**路由**：`/movie/:id`

**数据依赖**：
- 详情：`GET /api/movie/{movie_id}`
- 演职员：`GET /api/movie/{movie_id}/credits`
- 视频：`GET /api/movie/{movie_id}/videos`
- 相似推荐：`GET /api/movie/{movie_id}/similar`
- 评分分布：`GET /api/movie/{movie_id}/rating-distribution`

**交互说明**：
- 收藏按钮在未收藏时显示空心"🤍 想看"，已收藏显示实心"❤ 已收藏"
- 简介过长时默认截断 200 字符
- 预告片默认折叠，点击展开加载 iframe（防止不必要加载）
- 主演/导演名可点击，触发该人物搜索
- 相似推荐卡片点击跳转详情页

### 4.4 数据看板页 `GET /dashboard`

```
┌─────────────────────────────────────────────────────┐
│  📊 数据分析看板                                     │
│                                                       │
│  ┌─────────────────────────────────────────────────┐ │
│  │  年度佳片趋势                    [全球 ▼]       │ │
│  │                                                 │ │
│  │   📈 折线图                                    │ │
│  │    /\    /\                                    │ │
│  │   /  \  /  \    /\                             │ │
│  │  /    \/    \  /  \                            │ │
│  │ /            \/    \                           │ │
│  │ ─────────────────────────                      │ │
│  │ 1996        2010        2026                   │ │
│  └─────────────────────────────────────────────────┘ │
│                                                       │
│  ┌──────────────────┐ ┌────────────────────────────┐ │
│  │ 类型分布饼图      │ │ 导演作品排行 Top 10        │ │
│  │                  │ │                            │ │
│  │   🥧 玫瑰饼图    │ │ 诺兰   ████████████ 12部  │ │
│  │                  │ │ 斯皮尔  ██████████   10部  │ │
│  │                  │ │ 伯格                     │ │
│  │                  │ │ 大卫·  ████████     8部   │ │
│  │                  │ │ 芬奇                     │ │
│  └──────────────────┘ └────────────────────────────┘ │
│                                                       │
│  ┌─────────────────────────────────────────────────┐ │
│  │ 演员参演作品 Top 10                             │ │
│  │                                                 │ │
│  │ 塞缪尔·杰克逊  ████████████████████ 25部       │ │
│  │ 罗伯特·德尼罗  ██████████████      18部        │ │
│  │ ...                                             │ │
│  └─────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────┘
```

**路由**：`/dashboard`

**数据依赖**：
- 年度趋势：`GET /api/stats/yearly-trend?region=`
- 类型分布：`GET /api/stats/genre-distribution`
- 导演排行：`GET /api/stats/top-people?type=director`
- 演员排行：`GET /api/stats/top-people?type=actor`

**交互说明**：
- 点击饼图扇区 → 跳转 `/discover?with_genres=xxx`
- 点击导演/演员柱子 → 弹框展示其作品列表
- 点击年度趋势图年份点 → 弹框展示该年 Top 20 电影
- 所有图表响应式适配窗口宽度

### 4.5 个人收藏页 `GET /collection`

```
┌─────────────────────────────────────────────────────┐
│  📂 我的收藏                                         │
│                                                       │
│  ┌──────────┐ ┌────────────────────────────────────┐ │
│  │ 清单列表  │ │  科幻必看  → 5部                   │ │
│  │          │ │  ┌──────┐┌──────┐┌──────┐         │ │
│  │ 📁 科幻  │ │  │海报× ││海报  ││海报  │         │ │
│  │   必看   │ │  │星际  ││沙丘  ││降临  │         │ │
│  │          │ │  │穿越  ││8.7★ ││8.1★ │         │ │
│  │ 📁 爱情  │ │  └──────┘└──────┘└──────┘         │ │
│  │   经典   │ │  ┌──────┐┌──────┐                 │ │
│  │          │ │  │海报  ││海报  │                 │ │
│  │ 📁 豆瓣  │ │  │银翼  ││2001 │                 │ │
│  │   Top250 │ │  │杀手  ││太空 │                 │ │
│  │          │ │  └──────┘└──────┘                 │ │
│  │          │ │                                    │ │
│  │ [+新建]  │ │  📊 均分 8.4 | 科幻·冒险·剧情     │ │
│  │          │ │  [导出CSV]                         │ │
│  └──────────┘ └────────────────────────────────────┘ │
│                                                       │
│  ┌─────────────────────────────────────────────────┐ │
│  │  我的观影报告  📊 雷达图                         │ │
│  │                                                 │ │
│  │              科幻                               │ │
│  │              / \                                │ │
│  │             /   \                               │ │
│  │       动作 /     \ 冒险                          │ │
│  │           /   ·   \                             │ │
│  │          /         \                            │ │
│  │     剧情 ───────── 悬疑                          │ │
│  │                                                 │ │
│  └─────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────┘
```

**路由**：`/collection`

**数据依赖**：无后端请求，全部来自 localStorage (Pinia store)

**交互说明**：
- 左侧清单点击切换，右侧内容联动更新
- 电影卡片右上角 × 按钮移除收藏
- 新建清单弹出 `el-dialog` 输入框
- 导出 CSV 触发浏览器下载
- 雷达图在电影 ≥ 5 部时才显示

---

## 5. API 接口设计

### 5.1 接口总览

Base URL：`http://localhost:8000/api`

| 方法 | 路径 | 说明 | 缓存 |
|------|------|------|------|
| GET | `/api/trending` | 今日热门电影 | 15 min |
| GET | `/api/search` | 关键词搜索 | 15 min |
| GET | `/api/discover` | 多条件筛选 | 10 min |
| GET | `/api/movie/{id}` | 电影详情 | 30 min |
| GET | `/api/movie/{id}/credits` | 演职员信息 | 30 min |
| GET | `/api/movie/{id}/videos` | 预告片视频 | 30 min |
| GET | `/api/movie/{id}/similar` | 相似电影推荐 | 30 min |
| GET | `/api/movie/{id}/rating-distribution` | 评分分布数据 | 30 min |
| GET | `/api/stats/yearly-trend` | 年度趋势数据 | 30 min |
| GET | `/api/stats/genre-distribution` | 类型分布数据 | 30 min |
| GET | `/api/stats/top-people` | 导演/演员排行 | 1 hour |
| GET | `/api/stats/total-movies` | 已收录总数 | 1 hour |
| GET | `/api/person/{id}/movies` | 人物作品列表 | 30 min |

### 5.2 接口详细定义

#### GET /api/search

**请求参数**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| q | string | 是 | 搜索关键词 |
| page | int | 否 | 页码，默认 1 |

**成功响应 200**：
```json
{
  "page": 1,
  "total_pages": 10,
  "total_results": 200,
  "results": [
    {
      "id": 27205,
      "title": "Inception",
      "original_title": "Inception",
      "overview": "A thief who steals corporate secrets...",
      "poster_path": "/edv5CZvWj09upOsy2Y6IwDhK8bt.jpg",
      "backdrop_path": "/8ZTVqvKDQ8emSGUEMjsS4yHAwrp.jpg",
      "release_date": "2010-07-15",
      "vote_average": 8.4,
      "vote_count": 35234,
      "genre_ids": [28, 878, 12],
      "original_language": "en",
      "popularity": 85.3
    }
  ]
}
```

#### GET /api/discover

**请求参数**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| with_genres | string | 否 | 逗号分隔的类型 ID，如 `28,12` |
| primary_release_date.gte | string | 否 | 上映日期起始，如 `2020-01-01` |
| primary_release_date.lte | string | 否 | 上映日期截止，如 `2026-12-31` |
| vote_average.gte | float | 否 | 最低评分，如 `7.5` |
| with_original_language | string | 否 | 语言代码，如 `en` |
| sort_by | string | 否 | 排序方式，默认 `popularity.desc` |
| page | int | 否 | 页码，默认 1 |

**响应格式**：同 search 接口，`results` 字段结构一致。

#### GET /api/movie/{id}

**成功响应 200**：
```json
{
  "id": 27205,
  "title": "Inception",
  "original_title": "Inception",
  "tagline": "Your mind is the scene of the crime.",
  "overview": "A thief who steals corporate secrets...",
  "poster_path": "/edv5CZvWj09upOsy2Y6IwDhK8bt.jpg",
  "backdrop_path": "/8ZTVqvKDQ8emSGUEMjsS4yHAwrp.jpg",
  "release_date": "2010-07-15",
  "runtime": 148,
  "vote_average": 8.4,
  "vote_count": 35234,
  "genres": [
    {"id": 28, "name": "Action"},
    {"id": 878, "name": "Science Fiction"}
  ],
  "original_language": "en",
  "budget": 160000000,
  "revenue": 836836967,
  "status": "Released"
}
```

#### GET /api/movie/{id}/credits

**成功响应 200**：
```json
{
  "id": 27205,
  "cast": [
    {
      "id": 6193,
      "name": "Leonardo DiCaprio",
      "character": "Cobb",
      "profile_path": "/wo2hJpn04vbtmh0B9utCFGqo1kP.jpg",
      "order": 0
    }
  ],
  "crew": [
    {
      "id": 525,
      "name": "Christopher Nolan",
      "job": "Director",
      "department": "Directing",
      "profile_path": "/xuAIuYSmsUzKlUMBFGVZaWsY3DZ.jpg"
    }
  ]
}
```

#### GET /api/movie/{id}/similar

**成功响应 200**：
```json
{
  "movie_id": 27205,
  "similar": [
    {
      "id": 157336,
      "title": "Interstellar",
      "poster_path": "/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",
      "vote_average": 8.4,
      "release_date": "2014-11-05",
      "genre_ids": [12, 18, 878],
      "similarity_score": 0.92,
      "match_reasons": ["同导演", "同类型"]
    }
  ]
}
```

#### GET /api/movie/{id}/rating-distribution

**成功响应 200**：
```json
{
  "movie_id": 27205,
  "vote_average": 8.4,
  "vote_count": 35234,
  "distribution": [
    {"star": 1, "count": 85, "percentage": 0.24},
    {"star": 2, "count": 246, "percentage": 0.70},
    {"star": 3, "count": 1233, "percentage": 3.50},
    {"star": 4, "count": 9865, "percentage": 28.00},
    {"star": 5, "count": 23805, "percentage": 67.56}
  ]
}
```

#### GET /api/stats/yearly-trend

**请求参数**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| region | string | 否 | 地区过滤，默认空(全球)，可选 `US|CN|JP|KR` |

**成功响应 200**：
```json
{
  "region": null,
  "trend": [
    {"year": 1996, "count": 3241},
    {"year": 1997, "count": 3512},
    ...
    {"year": 2026, "count": 12084}
  ]
}
```

#### GET /api/stats/genre-distribution

**成功响应 200**：
```json
{
  "distribution": [
    {"genre_id": 18, "genre_name": "剧情", "count": 45210, "avg_vote": 6.8},
    {"genre_id": 35, "genre_name": "喜剧", "count": 38540, "avg_vote": 6.2},
    {"genre_id": 878, "genre_name": "科幻", "count": 12450, "avg_vote": 7.1}
  ]
}
```

#### GET /api/stats/top-people

**请求参数**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| type | string | 是 | `director` 或 `actor` |
| limit | int | 否 | 返回数量，默认 10 |

**成功响应 200**：
```json
{
  "type": "director",
  "rankings": [
    {
      "id": 525,
      "name": "Christopher Nolan",
      "profile_path": "/xuAIuYSmsUzKlUMBFGVZaWsY3DZ.jpg",
      "movie_count": 12,
      "avg_vote": 8.3
    }
  ]
}
```

### 5.3 错误响应格式

所有接口统一错误格式：

```json
{
  "error": true,
  "code": "RATE_LIMITED",
  "message": "请求过于频繁，请稍候再试"
}
```

| HTTP 状态码 | 说明 |
|-------------|------|
| 400 | 参数错误 |
| 404 | 电影/资源不存在 |
| 429 | TMDB 速率限制 |
| 500 | 服务器内部错误 |
| 502 | TMDB API 不可用 |

---

## 6. 数据模型

### 6.1 前端数据模型（TypeScript）

```typescript
// 电影摘要（列表用）
interface MovieSummary {
  id: number
  title: string
  original_title: string
  overview: string
  poster_path: string | null
  backdrop_path: string | null
  release_date: string
  vote_average: number
  vote_count: number
  genre_ids: number[]
  original_language: string
  popularity: number
}

// 电影详情
interface MovieDetail extends MovieSummary {
  tagline: string | null
  runtime: number | null
  genres: { id: number; name: string }[]
  budget: number
  revenue: number
  status: string
}

// 演职员
interface CastMember {
  id: number
  name: string
  character: string
  profile_path: string | null
  order: number
}

interface CrewMember {
  id: number
  name: string
  job: string
  department: string
  profile_path: string | null
}

interface Credits {
  id: number
  cast: CastMember[]
  crew: CrewMember[]
}

// 收藏清单
interface CollectionList {
  id: string          // UUID
  name: string
  createdAt: string   // ISO date
  movieIds: number[]  // 电影 ID 数组
}

// 收藏的电影元数据（存入 localStorage）
interface CollectedMovie {
  id: number
  title: string
  poster_path: string | null
  release_date: string
  vote_average: number
  genres: string[]    // 存储类型名称
  addedAt: string     // ISO date：加入收藏的时间
}

// localStorage 持久化结构
interface PersistedState {
  lists: CollectionList[]
  movies: Record<number, CollectedMovie>  // key 为 movie_id
}
```

### 6.2 localStorage 存储设计

**Key**：`yingmi_collection`

**Value**：`PersistedState` 序列化为 JSON

**预估大小**：假设 10 个清单，每个 50 部电影，约 100KB（在 localStorage 5MB 限制内非常充裕）

**读写策略**：
- Pinia store 初始化时从 localStorage 读取
- 每次增删改操作后，通过 Pinia `$subscribe` 自动持久化
- 导入时合并到现有数据（同名清单追加电影，同电影去重）

---

## 7. 技术架构

### 7.1 整体架构图

```
┌─────────────────────────────────────────────────┐
│                    前端 (Vue 3)                   │
│                                                  │
│  ┌──────────┐ ┌──────────┐ ┌──────────────────┐ │
│  │ 首页      │ │ 发现页    │ │ 详情页           │ │
│  │ HomeView │ │DiscoverV.│ │ MovieDetailView  │ │
│  └──────────┘ └──────────┘ └──────────────────┘ │
│  ┌──────────┐ ┌──────────┐                      │
│  │ 数据看板  │ │ 收藏页    │                      │
│  │DashboardV.│ │CollectView│                     │
│  └──────────┘ └──────────┘                      │
│                                                  │
│  ┌──────────────────────────────────────────────┐ │
│  │  Pinia Store (状态管理)                       │ │
│  │  ├─ movieStore   → 筛选/搜索/分页状态        │ │
│  │  └─ collectionStore → 收藏清单 (localStorage)│ │
│  └──────────────────────────────────────────────┘ │
│                                                  │
│  ┌──────────────────────────────────────────────┐ │
│  │  API Layer (axios)                           │ │
│  │  └─ baseURL: http://localhost:8000/api       │ │
│  └──────────────────────────────────────────────┘ │
└──────────────────────┬──────────────────────────┘
                       │ HTTP
┌──────────────────────┴──────────────────────────┐
│                  后端 (FastAPI)                   │
│                                                  │
│  ┌────────────┐ ┌────────────┐ ┌──────────────┐ │
│  │ /api/search │ │ /api/discover│ │ /api/movie/* │ │
│  └────────────┘ └────────────┘ └──────────────┘ │
│  ┌────────────┐ ┌────────────┐                  │
│  │ /api/stats/*│ │ Cache Layer │                 │
│  └────────────┘ └────────────┘                  │
│                                                  │
│  ┌──────────────────────────────────────────────┐ │
│  │  TMDB Client (httpx)                         │ │
│  │  └─ baseURL: https://api.themoviedb.org/3   │ │
│  └──────────────────────────────────────────────┘ │
└──────────────────────┬──────────────────────────┘
                       │ HTTPS
              ┌────────┴────────┐
              │   TMDB API      │
              └─────────────────┘
```

### 7.2 前端技术选型

| 类别 | 技术 | 版本 | 用途 |
|------|------|------|------|
| 框架 | Vue 3 | ^3.5 | Composition API + `<script setup>` |
| 语言 | TypeScript | ^5.x | 类型安全 |
| 构建 | Vite | ^6.x | 开发/打包 |
| 路由 | Vue Router | ^4.x | SPA 路由 |
| 状态管理 | Pinia | ^2.x | 全局状态 + localStorage 持久化 |
| HTTP | axios | ^1.x | API 请求 |
| UI 组件 | Element Plus | ^2.x | 布局、表单、弹框、分页等 |
| 图表 | ECharts | ^5.x | 数据看板可视化 |
| CSS | SCSS / CSS Variables | — | 自定义样式 + Element Plus 主题覆盖 |

### 7.3 后端技术选型

| 类别 | 技术 | 版本 | 用途 |
|------|------|------|------|
| 框架 | FastAPI | ^0.115 | REST API |
| 服务器 | uvicorn | ^0.30 | ASGI 启动 |
| HTTP 客户端 | httpx | ^0.28 | 异步请求 TMDB |
| 缓存 | Python dict + TTL | — | 简单内存缓存 |
| 环境变量 | python-dotenv | ^1.x | 读取 .env 中 API Key |
| 数据校验 | Pydantic | ^2.x | 请求参数校验 + 响应模型 |

### 7.4 项目目录结构

```
yingmi/
├── frontend/                     # Vue 3 前端
│   ├── src/
│   │   ├── api/                  # axios 封装 + API 函数
│   │   │   ├── index.ts          # axios 实例，baseURL 配置
│   │   │   ├── movie.ts          # 电影相关 API
│   │   │   └── stats.ts          # 统计相关 API
│   │   ├── assets/               # 静态资源
│   │   ├── components/           # 可复用组件
│   │   │   ├── MovieCard.vue     # 电影卡片
│   │   │   ├── MovieGrid.vue     # 电影网格
│   │   │   ├── FilterPanel.vue   # 筛选面板
│   │   │   ├── CastList.vue      # 主演列表
│   │   │   ├── RatingChart.vue   # 评分分布图
│   │   │   ├── SimilarMovies.vue # 相似推荐横向列表
│   │   │   └── CollectionDialog.vue  # 收藏清单选择弹框
│   │   ├── composables/          # 组合式函数
│   │   │   ├── useMovie.ts       # 电影相关逻辑
│   │   │   └── useChart.ts       # ECharts 封装
│   │   ├── router/
│   │   │   └── index.ts          # 路由定义
│   │   ├── stores/
│   │   │   ├── movie.ts          # 电影筛选/搜索状态
│   │   │   └── collection.ts     # 收藏清单状态 (localStorage)
│   │   ├── types/
│   │   │   └── index.ts          # TypeScript 类型定义
│   │   ├── views/
│   │   │   ├── HomeView.vue      # 首页
│   │   │   ├── DiscoverView.vue  # 发现页
│   │   │   ├── MovieDetailView.vue  # 电影详情页
│   │   │   ├── DashboardView.vue # 数据看板页
│   │   │   └── CollectionView.vue   # 个人收藏页
│   │   ├── App.vue
│   │   └── main.ts
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
│
├── backend/                      # FastAPI 后端
│   ├── app/
│   │   ├── main.py               # FastAPI 入口 + CORS 配置
│   │   ├── routers/
│   │   │   ├── movie.py          # /api/movie/* 路由
│   │   │   ├── discover.py       # /api/discover, /api/search, /api/trending
│   │   │   └── stats.py          # /api/stats/* 路由
│   │   ├── services/
│   │   │   ├── tmdb.py           # TMDB API 调用封装
│   │   │   ├── cache.py          # 内存缓存实现
│   │   │   ├── recommendation.py # 推荐算法
│   │   │   └── stats.py          # 统计聚合计算
│   │   ├── models/
│   │   │   └── schemas.py        # Pydantic 请求/响应模型
│   │   └── utils/
│   │       ├── constants.py      # Genre ID 映射等常量
│   │       └── rate_limit.py     # 令牌桶限流
│   ├── .env                      # TMDB_API_KEY=xxx (不提交)
│   ├── .env.example              # 环境变量示例
│   └── requirements.txt          # Python 依赖
│
├── .gitignore
├── PRD.md                        # 本文档
├── 需求梳理.md                    # 需求整理
└── README.md                     # 项目说明
```

---

## 8. 推荐算法设计

### 8.1 设计目标

TMDB 原生的 `/movie/{id}/similar` 接口是一个**黑盒**，无法控制推荐逻辑，且可能存在以下问题：
- 推荐结果偏向同系列/IP 电影（如《钢铁侠》推荐全是漫威）
- 不区分导演、类型、评分的权重
- 无法解释推荐理由

自定义算法的目标：**可解释、可调参、能体现技术能力**。

### 8.2 算法流程

```
输入：source_movie_id
        │
        ▼
Step 1: 获取源电影的属性
  - directors: List[str]    (导演列表)
  - genres: List[str]       (类型列表)
  - vote_average: float     (评分)
  - release_year: int       (上映年份)
        │
        ▼
Step 2: 构建候选池
  候选来源1: 同导演的其他作品 (TMDB /person/{id}/movie_credits)
  候选来源2: 同类型的 Top 50 (TMDB /discover/movie?with_genres=...&sort_by=vote_average.desc)
  候选来源3: 同年份区间的热门作品 (TMDB /discover/movie?year={y})
  合并去重，排除源电影本身
        │
        ▼
Step 3: 计算相似度分数 (加权求和)
  ┌─────────────────┬──────────┬────────────────────────┐
  │ 维度             │ 权重     │ 计算方式               │
  ├─────────────────┼──────────┼────────────────────────┤
  │ 导演一致         │ 40%      │ 共享导演数/候选导演数  │
  │ 类型重叠         │ 30%      │ Jaccard 相似度         │
  │ 评分接近度       │ 20%      │ 1 - |avg1-avg2|/10     │
  │ 年代接近度       │ 10%      │ 1 - |year1-year2|/30   │
  └─────────────────┴──────────┴────────────────────────┘
        │
        ▼
Step 4: 排序 + 生成推荐理由
  按 similarity_score 降序取 Top 5
  为每部电影生成 match_reasons 标签
        │
        ▼
输出：Top 5 相似电影 + 分数 + 理由
```

### 8.3 算法实现伪代码

```python
def compute_similarity(source, candidate):
    score = 0.0

    # 导演一致 (40%)
    shared_dirs = set(source.directors) & set(candidate.directors)
    if shared_dirs:
        score += 0.4 * (len(shared_dirs) / len(candidate.directors))

    # 类型重叠 Jaccard (30%)
    genre_overlap = len(set(source.genres) & set(candidate.genres))
    genre_union = len(set(source.genres) | set(candidate.genres))
    if genre_union > 0:
        score += 0.3 * (genre_overlap / genre_union)

    # 评分接近度 (20%)
    rating_diff = abs(source.vote_average - candidate.vote_average)
    score += 0.2 * (1 - rating_diff / 10)

    # 年代接近度 (10%)
    year_diff = abs(source.release_year - candidate.release_year)
    score += 0.1 * (1 - min(year_diff, 30) / 30)

    return score
```

### 8.4 推荐理由生成规则

| 条件 | 理由标签 |
|------|----------|
| 共享 ≥ 1 位导演 | `"同导演"` |
| Jaccard ≥ 0.5 | `"同类型"` |
| 评分差 ≤ 0.5 | `"评分相近"` |
| 年份差 ≤ 3 | `"同时代"` |

每部推荐电影最多展示前 2 个理由标签。

---

## 9. 开发计划

### 9.1 开发阶段

| 阶段 | 内容 | 预估人天 |
|------|------|----------|
| **P0: 基础设施** | 项目脚手架、目录结构、前后端通信联调 | 1 天 |
| **P1: 后端 API** | 所有接口实现 + TMDB 封装 + 缓存 + 限流 | 3 天 |
| **P2: 前端核心页面** | 首页 + 发现页 + 电影详情页 | 3 天 |
| **P3: 收藏功能** | 清单管理 + localStorage 持久化 + 导入导出 | 1.5 天 |
| **P4: 数据看板** | 4 张图表 + 交互联动 + 依赖接口 | 2 天 |
| **P5: 推荐算法** | 相似电影计算 + 推荐理由 + 接口联调 | 1 天 |
| **P6: 打磨** | 样式微调、loading/空状态/错误处理、性能优化 | 1.5 天 |

**总计**：约 12 人天（1 人全职约 2.5 周）

### 9.2 分支策略

- `main`：稳定分支
- `dev`：日常开发分支
- `feature/*`：功能分支（如 `feature/search-filter`、`feature/dashboard`）

### 9.3 环境变量

**backend/.env**（不提交到 Git）：

```env
TMDB_API_KEY=your_tmdb_api_key_here
```

**backend/.env.example**（提交）：

```env
TMDB_API_KEY=your_tmdb_api_key_here
```

### 9.4 启动说明

```bash
# 后端
cd backend
pip install -r requirements.txt
cp .env.example .env    # 编辑填入真实 API Key
uvicorn app.main:app --reload --port 8000

# 前端
cd frontend
npm install
npm run dev             # http://localhost:5173
```

---

## 附录 A：TMDB Genre ID 映射表

| ID | 英文名 | 中文名 |
|----|--------|--------|
| 28 | Action | 动作 |
| 12 | Adventure | 冒险 |
| 16 | Animation | 动画 |
| 35 | Comedy | 喜剧 |
| 80 | Crime | 犯罪 |
| 99 | Documentary | 纪录 |
| 18 | Drama | 剧情 |
| 10751 | Family | 家庭 |
| 14 | Fantasy | 奇幻 |
| 36 | History | 历史 |
| 27 | Horror | 恐怖 |
| 10402 | Music | 音乐 |
| 9648 | Mystery | 悬疑 |
| 10749 | Romance | 爱情 |
| 878 | Science Fiction | 科幻 |
| 10770 | TV Movie | 电视电影 |
| 53 | Thriller | 惊悚 |
| 10752 | War | 战争 |
| 37 | Western | 西部 |

## 附录 B：路由表

| 路径 | 视图 | 说明 |
|------|------|------|
| `/` | HomeView | 首页 |
| `/discover` | DiscoverView | 发现页（筛选+搜索） |
| `/movie/:id` | MovieDetailView | 电影详情 |
| `/dashboard` | DashboardView | 数据看板 |
| `/collection` | CollectionView | 个人收藏 |

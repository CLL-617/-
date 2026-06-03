# AI 健身减脂助手 实现计划

> **面向 AI 代理的工作者：** 必需子技能：使用 superpowers:subagent-driven-development（推荐）或 superpowers:executing-plans 逐任务实现此计划。步骤使用复选框（`- [ ]`）语法来跟踪进度。

**目标：** 构建一个面向年轻人的 AI 健身减脂微信小程序 MVP，包含首页、训练、饮食、个人中心 4 个模块共 10 个页面。

**架构：** UniApp + Vue3 前端 + 微信云开发（云函数 + 云数据库）。前端通过 Pinia 管理状态，通过封装的 API 模块调用云函数。云函数负责业务逻辑和数据库操作。深色主题 + 荧光绿强调色。

**技术栈：** UniApp, Vue3, Pinia, 微信云开发, 云数据库(MongoDB)

---

## 文件结构

```
ai-fitness-app/
├── src/
│   ├── pages/
│   │   ├── index/index.vue           # 首页
│   │   ├── index/checkin.vue         # 打卡页
│   │   ├── training/index.vue        # 训练主页
│   │   ├── training/detail.vue       # 训练详情
│   │   ├── diet/index.vue            # 饮食主页
│   │   ├── diet/add.vue              # 添加食物
│   │   ├── mine/index.vue            # 个人中心
│   │   ├── mine/profile.vue          # 编辑资料
│   │   ├── mine/history.vue          # 历史记录
│   │   └── login/index.vue           # 登录页
│   ├── components/
│   │   ├── ProgressRing.vue          # 进度环
│   │   ├── StatCard.vue              # 数据卡片
│   │   ├── MealCard.vue              # 餐次卡片
│   │   ├── ExerciseItem.vue          # 动作条目
│   │   └── CheckinCalendar.vue       # 打卡日历
│   ├── store/
│   │   ├── user.js                   # 用户状态
│   │   ├── diet.js                   # 饮食状态
│   │   └── training.js               # 训练状态
│   ├── api/
│   │   ├── user.js                   # 用户云函数调用
│   │   ├── training.js               # 训练云函数调用
│   │   ├── diet.js                   # 饮食云函数调用
│   │   └── checkin.js                # 打卡云函数调用
│   ├── utils/
│   │   ├── date.js                   # 日期工具
│   │   ├── calc.js                   # 热量/BMI 计算
│   │   └── storage.js                # 本地存储
│   ├── static/images/                # 静态图片
│   ├── App.vue
│   ├── main.js
│   ├── manifest.json
│   ├── pages.json                    # 路由配置
│   └── uni.scss                      # 全局样式变量
├── cloud/functions/
│   ├── user/index.js                 # 用户云函数
│   ├── training/index.js             # 训练云函数
│   ├── diet/index.js                 # 饮食云函数
│   ├── checkin/index.js              # 打卡云函数
│   └── seed/index.js                 # 种子数据云函数
├── package.json
└── README.md
```

---

## 任务 1：项目初始化

**文件：**
- 创建：`package.json`, `src/manifest.json`, `src/pages.json`, `src/main.js`, `src/App.vue`

- [ ] **步骤 1：创建项目目录和 package.json**

```bash
mkdir -p ai-fitness-app && cd ai-fitness-app
```

创建 `package.json`：

```json
{
  "name": "ai-fitness-app",
  "version": "1.0.0",
  "description": "AI 健身减脂助手微信小程序",
  "scripts": {
    "dev:mp-weixin": "uni -p mp-weixin",
    "build:mp-weixin": "uni build -p mp-weixin"
  },
  "dependencies": {
    "@dcloudio/uni-app": "3.0.0-4060620250520001",
    "@dcloudio/uni-mp-weixin": "3.0.0-4060620250520001",
    "@dcloudio/uni-components": "3.0.0-4060620250520001",
    "vue": "^3.4.0",
    "pinia": "^2.1.0"
  },
  "devDependencies": {
    "@dcloudio/vite-plugin-uni": "3.0.0-4060620250520001",
    "vite": "^5.0.0",
    "sass": "^1.69.0"
  }
}
```

- [ ] **步骤 2：创建目录结构**

```bash
mkdir -p src/pages/index src/pages/training src/pages/diet src/pages/mine src/pages/login
mkdir -p src/components src/store src/api src/utils src/static/images
mkdir -p cloud/functions/user cloud/functions/training cloud/functions/diet cloud/functions/checkin cloud/functions/seed
```

- [ ] **步骤 3：创建 src/manifest.json**

```json
{
  "name": "AI健身减脂助手",
  "appid": "",
  "description": "智能健身减脂小程序",
  "versionName": "1.0.0",
  "versionCode": "100",
  "transformPx": false,
  "mp-weixin": {
    "appid": "",
    "setting": {
      "urlCheck": false,
      "es6": true,
      "minified": true
    },
    "usingComponents": true,
    "optimization": {
      "subPackages": true
    },
    "cloudfunctionRoot": "cloud/functions/"
  }
}
```

- [ ] **步骤 4：创建 src/pages.json**

```json
{
  "pages": [
    { "path": "pages/index/index", "style": { "navigationStyle": "custom" } },
    { "path": "pages/index/checkin", "style": { "navigationBarTitleText": "打卡" } },
    { "path": "pages/training/index", "style": { "navigationStyle": "custom" } },
    { "path": "pages/training/detail", "style": { "navigationBarTitleText": "训练详情" } },
    { "path": "pages/diet/index", "style": { "navigationStyle": "custom" } },
    { "path": "pages/diet/add", "style": { "navigationBarTitleText": "添加食物" } },
    { "path": "pages/mine/index", "style": { "navigationStyle": "custom" } },
    { "path": "pages/mine/profile", "style": { "navigationBarTitleText": "编辑资料" } },
    { "path": "pages/mine/history", "style": { "navigationBarTitleText": "历史记录" } },
    { "path": "pages/login/index", "style": { "navigationStyle": "custom" } }
  ],
  "tabBar": {
    "color": "#8892B0",
    "selectedColor": "#00F5A0",
    "backgroundColor": "#1A1A2E",
    "borderStyle": "black",
    "list": [
      { "pagePath": "pages/index/index", "text": "首页", "iconPath": "static/images/tab-home.png", "selectedIconPath": "static/images/tab-home-active.png" },
      { "pagePath": "pages/training/index", "text": "训练", "iconPath": "static/images/tab-training.png", "selectedIconPath": "static/images/tab-training-active.png" },
      { "pagePath": "pages/diet/index", "text": "饮食", "iconPath": "static/images/tab-diet.png", "selectedIconPath": "static/images/tab-diet-active.png" },
      { "pagePath": "pages/mine/index", "text": "我的", "iconPath": "static/images/tab-mine.png", "selectedIconPath": "static/images/tab-mine-active.png" }
    ]
  },
  "globalStyle": {
    "navigationBarTextStyle": "white",
    "navigationBarTitleText": "AI健身减脂助手",
    "navigationBarBackgroundColor": "#1A1A2E",
    "backgroundColor": "#1A1A2E",
    "backgroundColorTop": "#1A1A2E",
    "backgroundColorBottom": "#1A1A2E"
  }
}
```

- [ ] **步骤 5：创建 src/main.js**

```js
import { createSSRApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'

export function createApp() {
  const app = createSSRApp(App)
  app.use(createPinia())
  return { app }
}
```

- [ ] **步骤 6：创建 src/App.vue**

```vue
<script setup>
import { onLaunch } from '@dcloudio/uni-app'

onLaunch(() => {
  // 初始化云开发
  if (wx.cloud) {
    wx.cloud.init({
      env: 'your-env-id',
      traceUser: true
    })
  }
})
</script>

<style lang="scss">
@import './uni.scss';

page {
  background-color: $bg-primary;
  color: $text-primary;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  font-size: 28rpx;
}
</style>
```

- [ ] **步骤 7：安装依赖验证**

```bash
cd ai-fitness-app && npm install
```

预期：依赖安装成功，无报错

---

## 任务 2：全局样式和主题

**文件：**
- 创建：`src/uni.scss`

- [ ] **步骤 1：创建全局样式变量**

```scss
// src/uni.scss

// 色彩系统
$bg-primary: #1A1A2E;
$bg-card: #16213E;
$accent: #00F5A0;
$accent-dim: rgba(0, 245, 160, 0.2);
$text-primary: #E0E0E0;
$text-secondary: #8892B0;
$text-muted: #4A5568;
$danger: #FF6B6B;
$success: #00F5A0;

// 间距
$page-padding: 32rpx;
$card-gap: 24rpx;
$card-padding: 32rpx;
$border-radius: 16rpx;

// 字体
$font-title: 36rpx;
$font-body: 28rpx;
$font-caption: 24rpx;
$font-number: 48rpx;

// 通用卡片样式
%card-base {
  background: $bg-card;
  border-radius: $border-radius;
  padding: $card-padding;
}

// 通用页面容器
%page-container {
  padding: $page-padding;
  min-height: 100vh;
  box-sizing: border-box;
}
```

- [ ] **步骤 2：验证样式可用**

在任意 `.vue` 文件中测试：

```vue
<style lang="scss" scoped>
.test { color: $accent; }
</style>
```

---

## 任务 3：工具函数

**文件：**
- 创建：`src/utils/date.js`, `src/utils/calc.js`, `src/utils/storage.js`

- [ ] **步骤 1：创建 src/utils/date.js**

```js
export function formatDate(date = new Date(), fmt = 'YYYY-MM-DD') {
  const y = date.getFullYear()
  const m = String(date.getMonth() + 1).padStart(2, '0')
  const d = String(date.getDate()).padStart(2, '0')
  return fmt.replace('YYYY', y).replace('MM', m).replace('DD', d)
}

export function getToday() {
  return formatDate(new Date())
}

export function getWeekday(dateStr) {
  const days = ['日', '一', '二', '三', '四', '五', '六']
  return '周' + days[new Date(dateStr).getDay()]
}

export function getMonthDays(year, month) {
  return new Date(year, month, 0).getDate()
}

export function getGreeting() {
  const h = new Date().getHours()
  if (h < 6) return '夜深了'
  if (h < 12) return '早上好'
  if (h < 14) return '中午好'
  if (h < 18) return '下午好'
  return '晚上好'
}
```

- [ ] **步骤 2：创建 src/utils/calc.js**

```js
export function calcBMI(weight, height) {
  if (!weight || !height) return 0
  const h = height / 100
  return +(weight / (h * h)).toFixed(1)
}

export function calcBMR(weight, height, age, gender = 1) {
  if (gender === 1) {
    return Math.round(88.362 + 13.397 * weight + 4.799 * height - 5.677 * age)
  }
  return Math.round(447.593 + 9.247 * weight + 3.098 * height - 4.330 * age)
}

export function calcTargetCalories(bmr, activityLevel = 1.4) {
  return Math.round(bmr * activityLevel - 500)
}

export function calcProgress(current, target) {
  if (!target) return 0
  return Math.min(Math.round((current / target) * 100), 100)
}

export function calcNutritionPercent(current, target) {
  if (!target) return 0
  return Math.min(Math.round((current / target) * 100), 100)
}
```

- [ ] **步骤 3：创建 src/utils/storage.js**

```js
const TOKEN_KEY = 'fitness_token'
const USER_KEY = 'fitness_user'

export function getToken() {
  return uni.getStorageSync(TOKEN_KEY) || ''
}

export function setToken(token) {
  uni.setStorageSync(TOKEN_KEY, token)
}

export function getUserInfo() {
  return uni.getStorageSync(USER_KEY) || null
}

export function setUserInfo(info) {
  uni.setStorageSync(USER_KEY, info)
}

export function clearStorage() {
  uni.removeStorageSync(TOKEN_KEY)
  uni.removeStorageSync(USER_KEY)
}
```

---

## 任务 4：云函数 API 封装

**文件：**
- 创建：`src/api/user.js`, `src/api/training.js`, `src/api/diet.js`, `src/api/checkin.js`

- [ ] **步骤 1：创建 src/api/user.js**

```js
export function login(userInfo) {
  return wx.cloud.callFunction({
    name: 'user',
    data: { action: 'login', userInfo }
  }).then(res => res.result)
}

export function getProfile() {
  return wx.cloud.callFunction({
    name: 'user',
    data: { action: 'getProfile' }
  }).then(res => res.result)
}

export function updateProfile(data) {
  return wx.cloud.callFunction({
    name: 'user',
    data: { action: 'updateProfile', ...data }
  }).then(res => res.result)
}
```

- [ ] **步骤 2：创建 src/api/training.js**

```js
export function getTrainingList(category = 'all') {
  return wx.cloud.callFunction({
    name: 'training',
    data: { action: 'getList', category }
  }).then(res => res.result)
}

export function getTrainingDetail(planId) {
  return wx.cloud.callFunction({
    name: 'training',
    data: { action: 'getDetail', planId }
  }).then(res => res.result)
}
```

- [ ] **步骤 3：创建 src/api/diet.js**

```js
export function getDietRecords(date) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'getRecords', date }
  }).then(res => res.result)
}

export function addDietFood(date, mealType, food) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'addFood', date, mealType, food }
  }).then(res => res.result)
}

export function removeDietFood(recordId, foodIndex) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'removeFood', recordId, foodIndex }
  }).then(res => res.result)
}

export function searchFood(keyword) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'searchFood', keyword }
  }).then(res => res.result)
}

export function getDailySummary(date) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'getDailySummary', date }
  }).then(res => res.result)
}
```

- [ ] **步骤 4：创建 src/api/checkin.js**

```js
export function checkin(data) {
  return wx.cloud.callFunction({
    name: 'checkin',
    data: { action: 'checkin', ...data }
  }).then(res => res.result)
}

export function getCheckinHistory(month) {
  return wx.cloud.callFunction({
    name: 'checkin',
    data: { action: 'getHistory', month }
  }).then(res => res.result)
}

export function getCheckinStats() {
  return wx.cloud.callFunction({
    name: 'checkin',
    data: { action: 'getStats' }
  }).then(res => res.result)
}
```

---

## 任务 5：Pinia 状态管理

**文件：**
- 创建：`src/store/user.js`, `src/store/diet.js`, `src/store/training.js`

- [ ] **步骤 1：创建 src/store/user.js**

```js
import { defineStore } from 'pinia'
import { getProfile } from '@/api/user'
import { calcBMI } from '@/utils/calc'

export const useUserStore = defineStore('user', {
  state: () => ({
    userInfo: null,
    isLoggedIn: false
  }),
  getters: {
    bmi(state) {
      if (!state.userInfo) return 0
      return calcBMI(state.userInfo.currentWeight, state.userInfo.height)
    },
    weightDiff(state) {
      if (!state.userInfo) return 0
      return +(state.userInfo.currentWeight - state.userInfo.targetWeight).toFixed(1)
    }
  },
  actions: {
    async fetchProfile() {
      const res = await getProfile()
      if (res && res.data) {
        this.userInfo = res.data
        this.isLoggedIn = true
      }
    },
    setUser(info) {
      this.userInfo = info
      this.isLoggedIn = true
    },
    logout() {
      this.userInfo = null
      this.isLoggedIn = false
    }
  }
})
```

- [ ] **步骤 2：创建 src/store/diet.js**

```js
import { defineStore } from 'pinia'
import { getDietRecords, getDailySummary } from '@/api/diet'
import { getToday } from '@/utils/date'

export const useDietStore = defineStore('diet', {
  state: () => ({
    currentDate: getToday(),
    records: [],
    dailySummary: { calories: 0, protein: 0, carbs: 0, fat: 0 },
    targets: { calories: 2000, protein: 150, carbs: 250, fat: 65 }
  }),
  actions: {
    async fetchRecords(date) {
      this.currentDate = date || getToday()
      const res = await getDietRecords(this.currentDate)
      this.records = res?.data || []
    },
    async fetchSummary(date) {
      const res = await getDailySummary(date || this.currentDate)
      if (res?.data) {
        this.dailySummary = res.data
      }
    },
    setTargets(targets) {
      this.targets = { ...this.targets, ...targets }
    }
  }
})
```

- [ ] **步骤 3：创建 src/store/training.js**

```js
import { defineStore } from 'pinia'
import { getTrainingList, getTrainingDetail } from '@/api/training'

export const useTrainingStore = defineStore('training', {
  state: () => ({
    category: 'all',
    plans: [],
    currentPlan: null
  }),
  actions: {
    async fetchPlans(category = 'all') {
      this.category = category
      const res = await getTrainingList(category)
      this.plans = res?.data || []
    },
    async fetchPlanDetail(planId) {
      const res = await getTrainingDetail(planId)
      this.currentPlan = res?.data || null
    }
  }
})
```

---

## 任务 6：公共组件

**文件：**
- 创建：`src/components/ProgressRing.vue`, `src/components/StatCard.vue`, `src/components/MealCard.vue`, `src/components/ExerciseItem.vue`, `src/components/CheckinCalendar.vue`

- [ ] **步骤 1：创建 src/components/ProgressRing.vue**

```vue
<template>
  <view class="ring-wrapper" @click="$emit('click')">
    <view class="ring-outer">
      <view class="ring-inner">
        <text class="ring-value">{{ value }}</text>
        <text class="ring-label">{{ label }}</text>
      </view>
    </view>
  </view>
</template>

<script setup>
defineProps({
  value: { type: [Number, String], default: 0 },
  label: { type: String, default: '' }
})
defineEmits(['click'])
</script>

<style lang="scss" scoped>
.ring-wrapper {
  display: flex;
  justify-content: center;
  padding: 32rpx 0;
}
.ring-outer {
  width: 280rpx;
  height: 280rpx;
  border-radius: 50%;
  border: 12rpx solid $accent;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 0 40rpx $accent-dim;
}
.ring-inner {
  display: flex;
  flex-direction: column;
  align-items: center;
}
.ring-value {
  font-size: $font-number;
  font-weight: 700;
  color: $accent;
}
.ring-label {
  font-size: $font-caption;
  color: $text-secondary;
  margin-top: 8rpx;
}
</style>
```

- [ ] **步骤 2：创建 src/components/StatCard.vue**

```vue
<template>
  <view class="stat-card">
    <view class="stat-icon">{{ icon }}</view>
    <view class="stat-info">
      <text class="stat-value">{{ value }}</text>
      <text class="stat-label">{{ label }}</text>
    </view>
  </view>
</template>

<script setup>
defineProps({
  icon: { type: String, default: '' },
  value: { type: [Number, String], default: 0 },
  label: { type: String, default: '' }
})
</script>

<style lang="scss" scoped>
.stat-card {
  @extend %card-base;
  display: flex;
  align-items: center;
  gap: 24rpx;
}
.stat-icon {
  font-size: 48rpx;
}
.stat-value {
  font-size: 40rpx;
  font-weight: 700;
  color: $text-primary;
  display: block;
}
.stat-label {
  font-size: $font-caption;
  color: $text-secondary;
  display: block;
  margin-top: 4rpx;
}
</style>
```

- [ ] **步骤 3：创建 src/components/MealCard.vue**

```vue
<template>
  <view class="meal-card" @click="$emit('click')">
    <view class="meal-header">
      <view class="meal-left">
        <text class="meal-icon">{{ icon }}</text>
        <text class="meal-name">{{ name }}</text>
      </view>
      <view class="meal-right">
        <text class="meal-cal">{{ totalCal }} kcal</text>
      </view>
    </view>
    <view class="meal-body" v-if="foods.length">
      <view class="food-item" v-for="(f, i) in foods" :key="i">
        <text class="food-name">{{ f.name }}</text>
        <text class="food-amount">{{ f.amount }}{{ f.unit }}</text>
        <text class="food-cal">{{ f.calories }}kcal</text>
      </view>
    </view>
    <view class="meal-empty" v-else>
      <text class="meal-empty-text">点击添加食物</text>
    </view>
  </view>
</template>

<script setup>
defineProps({
  icon: { type: String, default: '' },
  name: { type: String, default: '' },
  totalCal: { type: Number, default: 0 },
  foods: { type: Array, default: () => [] }
})
defineEmits(['click'])
</script>

<style lang="scss" scoped>
.meal-card {
  @extend %card-base;
  margin-bottom: $card-gap;
}
.meal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.meal-left {
  display: flex;
  align-items: center;
  gap: 16rpx;
}
.meal-icon { font-size: 40rpx; }
.meal-name { font-size: $font-body; font-weight: 600; color: $text-primary; }
.meal-cal { font-size: $font-body; color: $accent; font-weight: 600; }
.meal-body { margin-top: 24rpx; }
.food-item {
  display: flex;
  justify-content: space-between;
  padding: 12rpx 0;
  border-bottom: 1rpx solid rgba(255,255,255,0.05);
}
.food-name { font-size: $font-body; color: $text-primary; flex: 1; }
.food-amount { font-size: $font-caption; color: $text-secondary; margin-right: 24rpx; }
.food-cal { font-size: $font-caption; color: $text-muted; }
.meal-empty { margin-top: 24rpx; }
.meal-empty-text { font-size: $font-caption; color: $text-muted; }
</style>
```

- [ ] **步骤 4：创建 src/components/ExerciseItem.vue**

```vue
<template>
  <view class="exercise-item">
    <view class="exercise-gif">
      <image :src="gifUrl" mode="aspectFill" class="gif-img" />
    </view>
    <view class="exercise-info">
      <text class="exercise-name">{{ name }}</text>
      <text class="exercise-desc">{{ description }}</text>
      <view class="exercise-meta">
        <text class="meta-tag">{{ sets }}组 x {{ reps }}次</text>
        <text class="meta-tag">休息{{ restSeconds }}s</text>
      </view>
    </view>
  </view>
</template>

<script setup>
defineProps({
  name: { type: String, default: '' },
  description: { type: String, default: '' },
  gifUrl: { type: String, default: '' },
  sets: { type: Number, default: 0 },
  reps: { type: Number, default: 0 },
  restSeconds: { type: Number, default: 60 }
})
</script>

<style lang="scss" scoped>
.exercise-item {
  @extend %card-base;
  display: flex;
  gap: 24rpx;
  margin-bottom: $card-gap;
}
.exercise-gif {
  width: 180rpx;
  height: 180rpx;
  border-radius: 12rpx;
  overflow: hidden;
  flex-shrink: 0;
}
.gif-img { width: 100%; height: 100%; }
.exercise-info { flex: 1; display: flex; flex-direction: column; justify-content: center; }
.exercise-name { font-size: $font-body; font-weight: 600; color: $text-primary; }
.exercise-desc { font-size: $font-caption; color: $text-secondary; margin-top: 8rpx; }
.exercise-meta { display: flex; gap: 16rpx; margin-top: 16rpx; }
.meta-tag {
  font-size: 22rpx;
  color: $accent;
  background: $accent-dim;
  padding: 6rpx 16rpx;
  border-radius: 8rpx;
}
</style>
```

- [ ] **步骤 5：创建 src/components/CheckinCalendar.vue**

```vue
<template>
  <view class="calendar">
    <view class="calendar-header">
      <text class="cal-nav" @click="prevMonth">&lt;</text>
      <text class="cal-title">{{ year }}年{{ month }}月</text>
      <text class="cal-nav" @click="nextMonth">&gt;</text>
    </view>
    <view class="calendar-weeks">
      <text class="cal-week" v-for="d in weekDays" :key="d">{{ d }}</text>
    </view>
    <view class="calendar-days">
      <view class="cal-day" v-for="(d, i) in days" :key="i" :class="{ checked: d.checked, today: d.today, empty: !d.day }">
        <text v-if="d.day">{{ d.day }}</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'
import { getMonthDays } from '@/utils/date'

const props = defineProps({
  checkedDates: { type: Array, default: () => [] }
})

const weekDays = ['一', '二', '三', '四', '五', '六', '日']
const now = new Date()
const year = ref(now.getFullYear())
const month = ref(now.getMonth() + 1)

const days = computed(() => {
  const total = getMonthDays(year.value, month.value)
  const firstDay = new Date(year.value, month.value - 1, 1).getDay()
  const offset = firstDay === 0 ? 6 : firstDay - 1
  const result = []
  const todayStr = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')}`
  for (let i = 0; i < offset; i++) result.push({ day: 0 })
  for (let d = 1; d <= total; d++) {
    const dateStr = `${year.value}-${String(month.value).padStart(2, '0')}-${String(d).padStart(2, '0')}`
    result.push({ day: d, checked: props.checkedDates.includes(dateStr), today: dateStr === todayStr })
  }
  return result
})

function prevMonth() {
  if (month.value === 1) { year.value--; month.value = 12 }
  else month.value--
}
function nextMonth() {
  if (month.value === 12) { year.value++; month.value = 1 }
  else month.value++
}
</script>

<style lang="scss" scoped>
.calendar { @extend %card-base; }
.calendar-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24rpx; }
.cal-nav { font-size: 32rpx; color: $accent; padding: 8rpx 16rpx; }
.cal-title { font-size: $font-body; font-weight: 600; color: $text-primary; }
.calendar-weeks { display: grid; grid-template-columns: repeat(7, 1fr); margin-bottom: 16rpx; }
.cal-week { text-align: center; font-size: $font-caption; color: $text-muted; }
.calendar-days { display: grid; grid-template-columns: repeat(7, 1fr); gap: 8rpx; }
.cal-day {
  aspect-ratio: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  font-size: $font-caption;
  color: $text-secondary;
}
.cal-day.checked { background: $accent; color: $bg-primary; font-weight: 700; }
.cal-day.today { border: 2rpx solid $accent; }
.cal-day.empty { visibility: hidden; }
</style>
```

- [ ] **步骤 6：验证组件**

在任意页面中临时引入组件测试渲染是否正常。

---

## 任务 7：登录页

**文件：**
- 创建：`src/pages/login/index.vue`

- [ ] **步骤 1：创建登录页**

```vue
<template>
  <view class="login-page">
    <view class="login-logo">
      <text class="logo-icon">💪</text>
      <text class="logo-title">AI 健身减脂助手</text>
      <text class="logo-sub">你的私人健身教练</text>
    </view>
    <view class="login-form">
      <button class="login-btn" open-type="chooseAvatar" @chooseavatar="onChooseAvatar">
        微信一键登录
      </button>
      <view class="login-agreement">
        <checkbox :checked="agreed" @tap="agreed = !agreed" color="#00F5A0" />
        <text class="agreement-text">我已阅读并同意《用户协议》和《隐私政策》</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'
import { useUserStore } from '@/store/user'
import { login } from '@/api/user'

const userStore = useUserStore()
const agreed = ref(false)

async function onChooseAvatar(e) {
  if (!agreed.value) {
    uni.showToast({ title: '请先同意协议', icon: 'none' })
    return
  }
  const avatarUrl = e.detail.avatarUrl
  try {
    uni.showLoading({ title: '登录中...' })
    const res = await login({ avatarUrl })
    if (res?.data) {
      userStore.setUser(res.data)
      uni.switchTab({ url: '/pages/index/index' })
    }
  } catch (err) {
    uni.showToast({ title: '登录失败', icon: 'none' })
  } finally {
    uni.hideLoading()
  }
}
</script>

<style lang="scss" scoped>
.login-page {
  @extend %page-container;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
.login-logo { text-align: center; margin-bottom: 120rpx; }
.logo-icon { font-size: 120rpx; display: block; margin-bottom: 24rpx; }
.logo-title { font-size: 44rpx; font-weight: 700; color: $text-primary; display: block; }
.logo-sub { font-size: $font-body; color: $text-secondary; display: block; margin-top: 16rpx; }
.login-form { width: 100%; }
.login-btn {
  width: 100%;
  height: 96rpx;
  background: $accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 48rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}
.login-agreement {
  display: flex;
  align-items: center;
  justify-content: center;
  margin-top: 32rpx;
  gap: 8rpx;
}
.agreement-text { font-size: $font-caption; color: $text-muted; }
</style>
```

---

## 任务 8：首页

**文件：**
- 创建：`src/pages/index/index.vue`

- [ ] **步骤 1：创建首页**

```vue
<template>
  <view class="home-page">
    <!-- 顶部问候 -->
    <view class="home-header">
      <view>
        <text class="greeting">{{ greeting }}，{{ userName }}</text>
        <text class="date-text">{{ todayDate }} {{ weekday }}</text>
      </view>
    </view>

    <!-- 进度环 -->
    <ProgressRing :value="dietStore.dailySummary.calories" label="今日摄入 kcal" @click="goDiet" />

    <!-- 数据卡片 -->
    <view class="stat-row">
      <StatCard icon="🔥" :value="todayExercise" label="运动(分钟)" />
      <StatCard icon="📅" :value="checkinDays" label="打卡天数" />
    </view>

    <!-- AI 建议 -->
    <view class="ai-card">
      <text class="ai-label">AI 今日建议</text>
      <text class="ai-text">{{ aiSuggestion }}</text>
    </view>

    <!-- 快捷入口 -->
    <view class="quick-row">
      <view class="quick-btn" @click="goTraining">
        <text class="quick-icon">🏋️</text>
        <text class="quick-text">去训练</text>
      </view>
      <view class="quick-btn" @click="goCheckin">
        <text class="quick-icon">✅</text>
        <text class="quick-text">去打卡</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { useUserStore } from '@/store/user'
import { useDietStore } from '@/store/diet'
import { getCheckinStats } from '@/api/checkin'
import { getGreeting, getToday, getWeekday, formatDate } from '@/utils/date'
import ProgressRing from '@/components/ProgressRing.vue'
import StatCard from '@/components/StatCard.vue'

const userStore = useUserStore()
const dietStore = useDietStore()

const checkinDays = ref(0)
const todayExercise = ref(0)

const greeting = computed(() => getGreeting())
const userName = computed(() => userStore.userInfo?.nickName || '健身达人')
const todayDate = computed(() => formatDate(new Date(), 'MM月DD日'))
const weekday = computed(() => getWeekday(getToday()))
const aiSuggestion = ref('坚持每天运动 30 分钟，配合合理饮食，你会看到变化的！')

onShow(() => {
  loadData()
})

async function loadData() {
  await userStore.fetchProfile()
  await dietStore.fetchRecords()
  await dietStore.fetchSummary()
  try {
    const stats = await getCheckinStats()
    if (stats?.data) checkinDays.value = stats.data.totalDays || 0
  } catch (e) {}
}

function goDiet() { uni.switchTab({ url: '/pages/diet/index' }) }
function goTraining() { uni.switchTab({ url: '/pages/training/index' }) }
function goCheckin() { uni.navigateTo({ url: '/pages/index/checkin' }) }
</script>

<style lang="scss" scoped>
.home-page { @extend %page-container; }
.home-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16rpx; }
.greeting { font-size: $font-title; font-weight: 700; color: $text-primary; display: block; }
.date-text { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 8rpx; }
.stat-row { display: flex; gap: $card-gap; margin-bottom: $card-gap; }
.stat-row > * { flex: 1; }
.ai-card {
  @extend %card-base;
  margin-bottom: $card-gap;
  border-left: 6rpx solid $accent;
}
.ai-label { font-size: $font-caption; color: $accent; display: block; margin-bottom: 12rpx; }
.ai-text { font-size: $font-body; color: $text-primary; line-height: 1.6; }
.quick-row { display: flex; gap: $card-gap; }
.quick-btn {
  @extend %card-base;
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12rpx;
}
.quick-icon { font-size: 56rpx; }
.quick-text { font-size: $font-body; color: $text-primary; font-weight: 600; }
</style>
```

---

## 任务 9：打卡页

**文件：**
- 创建：`src/pages/index/checkin.vue`

- [ ] **步骤 1：创建打卡页**

```vue
<template>
  <view class="checkin-page">
    <view class="form-card">
      <text class="form-title">今日打卡</text>

      <view class="form-item">
        <text class="form-label">今日体重 (kg)</text>
        <input class="form-input" type="digit" v-model="form.weight" placeholder="请输入体重" />
      </view>

      <view class="form-item">
        <text class="form-label">运动时长 (分钟)</text>
        <input class="form-input" type="number" v-model="form.exerciseMinutes" placeholder="请输入时长" />
      </view>

      <view class="form-item">
        <text class="form-label">训练类型</text>
        <view class="type-grid">
          <view
            v-for="t in types"
            :key="t.value"
            class="type-item"
            :class="{ active: form.exerciseType === t.value }"
            @click="form.exerciseType = t.value"
          >
            <text class="type-icon">{{ t.icon }}</text>
            <text class="type-name">{{ t.label }}</text>
          </view>
        </view>
      </view>

      <view class="form-item">
        <text class="form-label">备注</text>
        <textarea class="form-textarea" v-model="form.note" placeholder="今天状态如何？" />
      </view>
    </view>

    <button class="submit-btn" @click="handleSubmit" :loading="loading">确认打卡</button>
  </view>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { checkin } from '@/api/checkin'
import { getToday } from '@/utils/date'

const loading = ref(false)
const form = reactive({
  weight: '',
  exerciseMinutes: '',
  exerciseType: 'chest',
  note: ''
})

const types = [
  { value: 'chest', label: '胸部', icon: '💪' },
  { value: 'back', label: '背部', icon: '🔙' },
  { value: 'leg', label: '腿部', icon: '🦵' },
  { value: 'shoulder', label: '肩部', icon: '🤷' },
  { value: 'hiit', label: 'HIIT', icon: '🔥' }
]

async function handleSubmit() {
  if (!form.weight) {
    uni.showToast({ title: '请输入体重', icon: 'none' })
    return
  }
  loading.value = true
  try {
    await checkin({
      weight: parseFloat(form.weight),
      exerciseMinutes: parseInt(form.exerciseMinutes) || 0,
      exerciseType: form.exerciseType,
      note: form.note,
      date: getToday()
    })
    uni.showToast({ title: '打卡成功！', icon: 'success' })
    setTimeout(() => uni.navigateBack(), 1500)
  } catch (e) {
    uni.showToast({ title: '打卡失败', icon: 'none' })
  } finally {
    loading.value = false
  }
}
</script>

<style lang="scss" scoped>
.checkin-page { @extend %page-container; }
.form-card { @extend %card-base; margin-bottom: 32rpx; }
.form-title { font-size: $font-title; font-weight: 700; color: $text-primary; display: block; margin-bottom: 32rpx; }
.form-item { margin-bottom: 32rpx; }
.form-label { font-size: $font-body; color: $text-secondary; display: block; margin-bottom: 16rpx; }
.form-input {
  width: 100%;
  height: 88rpx;
  background: $bg-primary;
  border-radius: 12rpx;
  padding: 0 24rpx;
  color: $text-primary;
  font-size: $font-body;
}
.form-textarea {
  width: 100%;
  height: 160rpx;
  background: $bg-primary;
  border-radius: 12rpx;
  padding: 24rpx;
  color: $text-primary;
  font-size: $font-body;
}
.type-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16rpx; }
.type-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20rpx;
  background: $bg-primary;
  border-radius: 12rpx;
  border: 2rpx solid transparent;
}
.type-item.active { border-color: $accent; background: $accent-dim; }
.type-icon { font-size: 40rpx; margin-bottom: 8rpx; }
.type-name { font-size: $font-caption; color: $text-secondary; }
.submit-btn {
  width: 100%;
  height: 96rpx;
  background: $accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 48rpx;
}
</style>
```

---

## 任务 10：训练模块

**文件：**
- 创建：`src/pages/training/index.vue`, `src/pages/training/detail.vue`

- [ ] **步骤 1：创建训练主页**

```vue
<template>
  <view class="training-page">
    <view class="training-header">
      <text class="page-title">训练计划</text>
    </view>

    <!-- 分类 Tab -->
    <scroll-view scroll-x class="tab-scroll">
      <view
        v-for="c in categories"
        :key="c.value"
        class="tab-item"
        :class="{ active: currentCategory === c.value }"
        @click="switchCategory(c.value)"
      >
        <text>{{ c.label }}</text>
      </view>
    </scroll-view>

    <!-- 训练列表 -->
    <view class="plan-list">
      <view class="plan-card" v-for="p in trainingStore.plans" :key="p._id" @click="goDetail(p._id)">
        <view class="plan-top">
          <text class="plan-name">{{ p.name }}</text>
          <view class="plan-tag" :class="p.difficulty">{{ difficultyMap[p.difficulty] }}</view>
        </view>
        <view class="plan-meta">
          <text class="meta-item">⏱ {{ p.duration }}分钟</text>
          <text class="meta-item">💪 {{ p.exercises.length }}个动作</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useTrainingStore } from '@/store/training'

const trainingStore = useTrainingStore()

const categories = [
  { value: 'all', label: '全部' },
  { value: 'chest', label: '胸部' },
  { value: 'back', label: '背部' },
  { value: 'leg', label: '腿部' },
  { value: 'shoulder', label: '肩部' },
  { value: 'hiit', label: 'HIIT' }
]
const currentCategory = ref('all')
const difficultyMap = { easy: '入门', medium: '进阶', hard: '挑战' }

onMounted(() => trainingStore.fetchPlans())

function switchCategory(cat) {
  currentCategory.value = cat
  trainingStore.fetchPlans(cat)
}

function goDetail(id) {
  uni.navigateTo({ url: `/pages/training/detail?id=${id}` })
}
</script>

<style lang="scss" scoped>
.training-page { @extend %page-container; }
.training-header { margin-bottom: 24rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }
.tab-scroll { white-space: nowrap; margin-bottom: 24rpx; }
.tab-item {
  display: inline-block;
  padding: 16rpx 32rpx;
  margin-right: 16rpx;
  border-radius: 32rpx;
  background: $bg-card;
  font-size: $font-body;
  color: $text-secondary;
}
.tab-item.active { background: $accent; color: $bg-primary; font-weight: 600; }
.plan-list { display: flex; flex-direction: column; gap: $card-gap; }
.plan-card { @extend %card-base; }
.plan-top { display: flex; justify-content: space-between; align-items: center; }
.plan-name { font-size: $font-body; font-weight: 600; color: $text-primary; }
.plan-tag {
  font-size: 22rpx;
  padding: 6rpx 16rpx;
  border-radius: 8rpx;
  background: $accent-dim;
  color: $accent;
}
.plan-tag.hard { background: rgba(255,107,107,0.2); color: $danger; }
.plan-meta { display: flex; gap: 32rpx; margin-top: 16rpx; }
.meta-item { font-size: $font-caption; color: $text-secondary; }
</style>
```

- [ ] **步骤 2：创建训练详情页**

```vue
<template>
  <view class="detail-page" v-if="plan">
    <view class="detail-header">
      <text class="detail-name">{{ plan.name }}</text>
      <view class="detail-meta">
        <text>⏱ {{ plan.duration }}分钟</text>
        <text>💪 {{ plan.exercises.length }}个动作</text>
      </view>
    </view>

    <view class="exercise-list">
      <ExerciseItem
        v-for="(ex, i) in plan.exercises"
        :key="i"
        :name="ex.name"
        :description="ex.description"
        :gifUrl="ex.gifUrl"
        :sets="ex.sets"
        :reps="ex.reps"
        :restSeconds="ex.restSeconds"
      />
    </view>

    <view class="bottom-bar">
      <button class="start-btn" @click="handleStart">开始训练</button>
    </view>
  </view>
</template>

<script setup>
import { onMounted } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import { useTrainingStore } from '@/store/training'
import ExerciseItem from '@/components/ExerciseItem.vue'

const trainingStore = useTrainingStore()
const plan = computed(() => trainingStore.currentPlan)

onLoad((options) => {
  if (options.id) trainingStore.fetchPlanDetail(options.id)
})

function handleStart() {
  uni.showToast({ title: '训练开始！加油！', icon: 'none' })
}
</script>

<style lang="scss" scoped>
.detail-page { @extend %page-container; padding-bottom: 160rpx; }
.detail-header { margin-bottom: 32rpx; }
.detail-name { font-size: 44rpx; font-weight: 700; color: $text-primary; display: block; }
.detail-meta { display: flex; gap: 32rpx; margin-top: 16rpx; font-size: $font-caption; color: $text-secondary; }
.exercise-list { display: flex; flex-direction: column; }
.bottom-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 24rpx 32rpx;
  background: $bg-primary;
}
.start-btn {
  width: 100%;
  height: 96rpx;
  background: $accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 48rpx;
}
</style>
```

---

## 任务 11：饮食模块

**文件：**
- 创建：`src/pages/diet/index.vue`, `src/pages/diet/add.vue`

- [ ] **步骤 1：创建饮食主页**

```vue
<template>
  <view class="diet-page">
    <view class="diet-header">
      <text class="page-title">饮食记录</text>
      <text class="date-text">{{ dietStore.currentDate }}</text>
    </view>

    <!-- 营养汇总 -->
    <view class="summary-card">
      <view class="summary-main">
        <text class="summary-cal">{{ dietStore.dailySummary.calories }}</text>
        <text class="summary-label">/ {{ dietStore.targets.calories }} kcal</text>
      </view>
      <view class="summary-bars">
        <view class="bar-item" v-for="n in nutrients" :key="n.key">
          <text class="bar-label">{{ n.label }}</text>
          <view class="bar-track">
            <view class="bar-fill" :style="{ width: n.percent + '%' }"></view>
          </view>
          <text class="bar-value">{{ n.current }}g</text>
        </view>
      </view>
    </view>

    <!-- 四餐 -->
    <MealCard
      v-for="m in meals"
      :key="m.type"
      :icon="m.icon"
      :name="m.name"
      :totalCal="getMealCal(m.type)"
      :foods="getMealFoods(m.type)"
      @click="goAdd(m.type)"
    />

    <!-- FAB -->
    <view class="fab" @click="goAdd('lunch')">
      <text class="fab-icon">+</text>
    </view>
  </view>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { useDietStore } from '@/store/diet'
import { calcNutritionPercent } from '@/utils/calc'
import MealCard from '@/components/MealCard.vue'

const dietStore = useDietStore()

const meals = [
  { type: 'breakfast', name: '早餐', icon: '🌅' },
  { type: 'lunch', name: '午餐', icon: '☀️' },
  { type: 'dinner', name: '晚餐', icon: '🌙' },
  { type: 'snack', name: '加餐', icon: '🍎' }
]

const nutrients = computed(() => {
  const s = dietStore.dailySummary
  const t = dietStore.targets
  return [
    { key: 'protein', label: '蛋白质', current: s.protein, percent: calcNutritionPercent(s.protein, t.protein) },
    { key: 'carbs', label: '碳水', current: s.carbs, percent: calcNutritionPercent(s.carbs, t.carbs) },
    { key: 'fat', label: '脂肪', current: s.fat, percent: calcNutritionPercent(s.fat, t.fat) }
  ]
})

function getMealCal(type) {
  const rec = dietStore.records.find(r => r.mealType === type)
  return rec?.totalCalories || 0
}
function getMealFoods(type) {
  const rec = dietStore.records.find(r => r.mealType === type)
  return rec?.foods || []
}

onShow(() => {
  dietStore.fetchRecords()
  dietStore.fetchSummary()
})

function goAdd(mealType) {
  uni.navigateTo({ url: `/pages/diet/add?mealType=${mealType}` })
}
</script>

<style lang="scss" scoped>
.diet-page { @extend %page-container; padding-bottom: 120rpx; }
.diet-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }
.date-text { font-size: $font-caption; color: $text-secondary; }
.summary-card { @extend %card-base; margin-bottom: $card-gap; }
.summary-main { text-align: center; margin-bottom: 24rpx; }
.summary-cal { font-size: 72rpx; font-weight: 700; color: $accent; }
.summary-label { font-size: $font-body; color: $text-secondary; margin-left: 8rpx; }
.summary-bars { display: flex; flex-direction: column; gap: 16rpx; }
.bar-item { display: flex; align-items: center; gap: 16rpx; }
.bar-label { font-size: $font-caption; color: $text-secondary; width: 80rpx; }
.bar-track { flex: 1; height: 12rpx; background: $bg-primary; border-radius: 6rpx; overflow: hidden; }
.bar-fill { height: 100%; background: $accent; border-radius: 6rpx; transition: width 0.3s; }
.bar-value { font-size: $font-caption; color: $text-muted; width: 80rpx; text-align: right; }
.fab {
  position: fixed;
  right: 32rpx;
  bottom: 140rpx;
  width: 100rpx;
  height: 100rpx;
  border-radius: 50%;
  background: $accent;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8rpx 32rpx $accent-dim;
}
.fab-icon { font-size: 48rpx; color: $bg-primary; font-weight: 700; }
</style>
```

- [ ] **步骤 2：创建添加食物页**

```vue
<template>
  <view class="add-page">
    <!-- 搜索框 -->
    <view class="search-bar">
      <input class="search-input" v-model="keyword" placeholder="搜索食物" @input="onSearch" />
    </view>

    <!-- 搜索结果 / 热门食物 -->
    <view class="food-list">
      <view class="food-item" v-for="f in showFoods" :key="f._id" @click="selectFood(f)">
        <view class="food-info">
          <text class="food-name">{{ f.name }}</text>
          <text class="food-meta">{{ f.calories }}kcal/100g · 蛋白{{ f.protein }}g</text>
        </view>
        <text class="food-cat">{{ f.category }}</text>
      </view>
    </view>

    <!-- 已选食物 -->
    <view class="selected-card" v-if="selected">
      <text class="selected-name">{{ selected.name }}</text>
      <view class="amount-row">
        <text class="amount-label">数量</text>
        <view class="amount-control">
          <view class="amount-btn" @click="amount = Math.max(1, amount - 1)">-</view>
          <text class="amount-value">{{ amount }}{{ selected.unit }}</text>
          <view class="amount-btn" @click="amount++">+</view>
        </view>
      </view>
      <view class="cal-preview">
        <text>约 {{ Math.round(selected.calories * amount * selected.unitWeight / 100) }} kcal</text>
      </view>
      <button class="confirm-btn" @click="handleConfirm">确认添加</button>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import { searchFood, addDietFood } from '@/api/diet'
import { getToday } from '@/utils/date'

const keyword = ref('')
const foods = ref([])
const selected = ref(null)
const amount = ref(1)
const mealType = ref('lunch')

const showFoods = computed(() => foods.value)

onLoad((options) => {
  mealType.value = options.mealType || 'lunch'
  loadHotFoods()
})

async function loadHotFoods() {
  const res = await searchFood('')
  foods.value = res?.data || []
}

async function onSearch() {
  if (!keyword.value) { loadHotFoods(); return }
  const res = await searchFood(keyword.value)
  foods.value = res?.data || []
}

function selectFood(f) {
  selected.value = f
  amount.value = 1
}

async function handleConfirm() {
  if (!selected.value) return
  const f = selected.value
  const cal = Math.round(f.calories * amount.value * f.unitWeight / 100)
  const protein = +(f.protein * amount.value * f.unitWeight / 100).toFixed(1)
  const carbs = +(f.carbs * amount.value * f.unitWeight / 100).toFixed(1)
  const fat = +(f.fat * amount.value * f.unitWeight / 100).toFixed(1)

  try {
    await addDietFood(getToday(), mealType.value, {
      foodId: f._id,
      name: f.name,
      amount: amount.value,
      unit: f.unit,
      calories: cal,
      protein,
      carbs,
      fat
    })
    uni.showToast({ title: '添加成功', icon: 'success' })
    setTimeout(() => uni.navigateBack(), 1000)
  } catch (e) {
    uni.showToast({ title: '添加失败', icon: 'none' })
  }
}
</script>

<style lang="scss" scoped>
.add-page { @extend %page-container; }
.search-bar { margin-bottom: 24rpx; }
.search-input {
  width: 100%;
  height: 88rpx;
  background: $bg-card;
  border-radius: 44rpx;
  padding: 0 32rpx;
  color: $text-primary;
  font-size: $font-body;
}
.food-list { margin-bottom: 32rpx; }
.food-item {
  @extend %card-base;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12rpx;
}
.food-name { font-size: $font-body; color: $text-primary; display: block; }
.food-meta { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 8rpx; }
.food-cat { font-size: $font-caption; color: $text-muted; }
.selected-card {
  @extend %card-base;
  border: 2rpx solid $accent;
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  border-radius: 32rpx 32rpx 0 0;
  padding-bottom: 48rpx;
}
.selected-name { font-size: $font-title; font-weight: 700; color: $text-primary; display: block; margin-bottom: 24rpx; }
.amount-row { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24rpx; }
.amount-label { font-size: $font-body; color: $text-secondary; }
.amount-control { display: flex; align-items: center; gap: 24rpx; }
.amount-btn {
  width: 64rpx;
  height: 64rpx;
  border-radius: 50%;
  background: $bg-primary;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32rpx;
  color: $accent;
}
.amount-value { font-size: 36rpx; font-weight: 700; color: $text-primary; }
.cal-preview { text-align: center; margin-bottom: 24rpx; font-size: $font-body; color: $accent; }
.confirm-btn {
  width: 100%;
  height: 88rpx;
  background: $accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 44rpx;
}
</style>
```

---

## 任务 12：个人中心

**文件：**
- 创建：`src/pages/mine/index.vue`, `src/pages/mine/profile.vue`, `src/pages/mine/history.vue`

- [ ] **步骤 1：创建个人中心主页**

```vue
<template>
  <view class="mine-page">
    <view class="profile-header">
      <image class="avatar" :src="userStore.userInfo?.avatarUrl || '/static/images/default-avatar.png'" />
      <text class="nickname">{{ userStore.userInfo?.nickName || '未登录' }}</text>
    </view>

    <!-- 目标卡片 -->
    <view class="goal-card" v-if="userStore.isLoggedIn">
      <view class="goal-item">
        <text class="goal-value">{{ userStore.userInfo?.targetWeight }}kg</text>
        <text class="goal-label">目标体重</text>
      </view>
      <view class="goal-divider"></view>
      <view class="goal-item">
        <text class="goal-value">{{ userStore.weightDiff }}kg</text>
        <text class="goal-label">还需减重</text>
      </view>
      <view class="goal-divider"></view>
      <view class="goal-item">
        <text class="goal-value">{{ userStore.bmi }}</text>
        <text class="goal-label">BMI</text>
      </view>
    </view>

    <!-- 菜单列表 -->
    <view class="menu-list">
      <view class="menu-item" @click="goProfile">
        <text class="menu-icon">👤</text>
        <text class="menu-text">编辑资料</text>
        <text class="menu-arrow">></text>
      </view>
      <view class="menu-item" @click="goHistory">
        <text class="menu-icon">📊</text>
        <text class="menu-text">历史记录</text>
        <text class="menu-arrow">></text>
      </view>
      <view class="menu-item" @click="handleLogout">
        <text class="menu-icon">🚪</text>
        <text class="menu-text">退出登录</text>
        <text class="menu-arrow">></text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { useUserStore } from '@/store/user'
import { clearStorage } from '@/utils/storage'

const userStore = useUserStore()

function goProfile() { uni.navigateTo({ url: '/pages/mine/profile' }) }
function goHistory() { uni.navigateTo({ url: '/pages/mine/history' }) }
function handleLogout() {
  clearStorage()
  userStore.logout()
  uni.redirectTo({ url: '/pages/login/index' })
}
</script>

<style lang="scss" scoped>
.mine-page { @extend %page-container; }
.profile-header { display: flex; flex-direction: column; align-items: center; padding: 48rpx 0; }
.avatar { width: 160rpx; height: 160rpx; border-radius: 50%; border: 4rpx solid $accent; }
.nickname { font-size: $font-title; font-weight: 700; color: $text-primary; margin-top: 16rpx; }
.goal-card {
  @extend %card-base;
  display: flex;
  justify-content: space-around;
  align-items: center;
  margin-bottom: $card-gap;
}
.goal-item { text-align: center; }
.goal-value { font-size: 40rpx; font-weight: 700; color: $accent; display: block; }
.goal-label { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 8rpx; }
.goal-divider { width: 1rpx; height: 64rpx; background: rgba(255,255,255,0.1); }
.menu-list { @extend %card-base; padding: 0; }
.menu-item {
  display: flex;
  align-items: center;
  padding: 32rpx;
  border-bottom: 1rpx solid rgba(255,255,255,0.05);
}
.menu-icon { font-size: 40rpx; margin-right: 24rpx; }
.menu-text { flex: 1; font-size: $font-body; color: $text-primary; }
.menu-arrow { font-size: $font-body; color: $text-muted; }
</style>
```

- [ ] **步骤 2：创建编辑资料页**

```vue
<template>
  <view class="profile-page">
    <view class="form-card">
      <view class="form-item">
        <text class="form-label">身高 (cm)</text>
        <input class="form-input" type="digit" v-model="form.height" />
      </view>
      <view class="form-item">
        <text class="form-label">当前体重 (kg)</text>
        <input class="form-input" type="digit" v-model="form.currentWeight" />
      </view>
      <view class="form-item">
        <text class="form-label">目标体重 (kg)</text>
        <input class="form-input" type="digit" v-model="form.targetWeight" />
      </view>
      <view class="form-item">
        <text class="form-label">生日</text>
        <picker mode="date" :value="form.birthday" @change="form.birthday = $event.detail.value">
          <text class="form-input picker-text">{{ form.birthday || '请选择' }}</text>
        </picker>
      </view>
      <view class="bmi-display" v-if="bmi > 0">
        <text class="bmi-label">当前 BMI</text>
        <text class="bmi-value">{{ bmi }}</text>
      </view>
    </view>
    <button class="save-btn" @click="handleSave">保存</button>
  </view>
</template>

<script setup>
import { reactive, computed } from 'vue'
import { useUserStore } from '@/store/user'
import { updateProfile } from '@/api/user'
import { calcBMI } from '@/utils/calc'

const userStore = useUserStore()
const form = reactive({
  height: userStore.userInfo?.height || '',
  currentWeight: userStore.userInfo?.currentWeight || '',
  targetWeight: userStore.userInfo?.targetWeight || '',
  birthday: userStore.userInfo?.birthday || ''
})

const bmi = computed(() => calcBMI(parseFloat(form.currentWeight), parseFloat(form.height)))

async function handleSave() {
  try {
    await updateProfile({
      height: parseFloat(form.height),
      currentWeight: parseFloat(form.currentWeight),
      targetWeight: parseFloat(form.targetWeight),
      birthday: form.birthday
    })
    await userStore.fetchProfile()
    uni.showToast({ title: '保存成功', icon: 'success' })
    setTimeout(() => uni.navigateBack(), 1000)
  } catch (e) {
    uni.showToast({ title: '保存失败', icon: 'none' })
  }
}
</script>

<style lang="scss" scoped>
.profile-page { @extend %page-container; }
.form-card { @extend %card-base; margin-bottom: 32rpx; }
.form-item { margin-bottom: 32rpx; }
.form-label { font-size: $font-body; color: $text-secondary; display: block; margin-bottom: 12rpx; }
.form-input {
  width: 100%;
  height: 88rpx;
  background: $bg-primary;
  border-radius: 12rpx;
  padding: 0 24rpx;
  color: $text-primary;
  font-size: $font-body;
  box-sizing: border-box;
}
.picker-text { line-height: 88rpx; }
.bmi-display { display: flex; justify-content: space-between; align-items: center; padding: 24rpx 0; border-top: 1rpx solid rgba(255,255,255,0.05); }
.bmi-label { font-size: $font-body; color: $text-secondary; }
.bmi-value { font-size: 40rpx; font-weight: 700; color: $accent; }
.save-btn {
  width: 100%;
  height: 96rpx;
  background: $accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 48rpx;
}
</style>
```

- [ ] **步骤 3：创建历史记录页**

```vue
<template>
  <view class="history-page">
    <!-- 统计卡片 -->
    <view class="stats-row">
      <view class="stat-box">
        <text class="stat-num">{{ stats.streak }}</text>
        <text class="stat-desc">连续打卡</text>
      </view>
      <view class="stat-box">
        <text class="stat-num">{{ stats.monthDays }}</text>
        <text class="stat-desc">本月打卡</text>
      </view>
    </view>

    <!-- 打卡日历 -->
    <CheckinCalendar :checkedDates="checkedDates" />
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getCheckinHistory, getCheckinStats } from '@/api/checkin'
import { formatDate } from '@/utils/date'
import CheckinCalendar from '@/components/CheckinCalendar.vue'

const stats = ref({ streak: 0, monthDays: 0 })
const checkedDates = ref([])

onMounted(async () => {
  const statsRes = await getCheckinStats()
  if (statsRes?.data) stats.value = statsRes.data

  const month = formatDate(new Date(), 'YYYY-MM')
  const historyRes = await getCheckinHistory(month)
  if (historyRes?.data) {
    checkedDates.value = historyRes.data.map(c => c.date)
  }
})
</script>

<style lang="scss" scoped>
.history-page { @extend %page-container; }
.stats-row { display: flex; gap: $card-gap; margin-bottom: $card-gap; }
.stat-box {
  @extend %card-base;
  flex: 1;
  text-align: center;
}
.stat-num { font-size: 56rpx; font-weight: 700; color: $accent; display: block; }
.stat-desc { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 8rpx; }
</style>
```

---

## 任务 13：云函数实现

**文件：**
- 创建：`cloud/functions/user/index.js`, `cloud/functions/training/index.js`, `cloud/functions/diet/index.js`, `cloud/functions/checkin/index.js`

- [ ] **步骤 1：创建 user 云函数**

`cloud/functions/user/index.js`：

```js
const cloud = require('wx-server-sdk')
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV })
const db = cloud.database()

exports.main = async (event, context) => {
  const { OPENID } = cloud.getWXContext()
  const { action } = event

  switch (action) {
    case 'login': {
      const { userInfo } = event
      const userCol = db.collection('users')
      const existing = await userCol.doc(OPENID).get().catch(() => null)

      if (existing?.data) {
        await userCol.doc(OPENID).update({
          data: { ...userInfo, updatedAt: db.serverDate() }
        })
        return { data: { ...existing.data, ...userInfo } }
      }

      await userCol.add({
        data: {
          _id: OPENID,
          ...userInfo,
          height: 0,
          currentWeight: 0,
          targetWeight: 0,
          birthday: '',
          targetDays: 90,
          createdAt: db.serverDate(),
          updatedAt: db.serverDate()
        }
      })
      return { data: { _id: OPENID, ...userInfo } }
    }

    case 'getProfile': {
      const res = await db.collection('users').doc(OPENID).get()
      return { data: res.data }
    }

    case 'updateProfile': {
      const { action: _, ...data } = event
      await db.collection('users').doc(OPENID).update({
        data: { ...data, updatedAt: db.serverDate() }
      })
      return { success: true }
    }

    default:
      return { error: 'Unknown action' }
  }
}
```

- [ ] **步骤 2：创建 training 云函数**

`cloud/functions/training/index.js`：

```js
const cloud = require('wx-server-sdk')
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV })
const db = cloud.database()

exports.main = async (event) => {
  const { action } = event

  switch (action) {
    case 'getList': {
      const { category } = event
      let query = db.collection('training_plans')
      if (category && category !== 'all') {
        query = query.where({ category })
      }
      const res = await query.limit(20).get()
      return { data: res.data }
    }

    case 'getDetail': {
      const { planId } = event
      const res = await db.collection('training_plans').doc(planId).get()
      return { data: res.data }
    }

    default:
      return { error: 'Unknown action' }
  }
}
```

- [ ] **步骤 3：创建 diet 云函数**

`cloud/functions/diet/index.js`：

```js
const cloud = require('wx-server-sdk')
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV })
const db = cloud.database()
const _ = db.command

exports.main = async (event) => {
  const { OPENID } = cloud.getWXContext()
  const { action } = event

  switch (action) {
    case 'getRecords': {
      const { date } = event
      const res = await db.collection('diet_records')
        .where({ userId: OPENID, date })
        .get()
      return { data: res.data }
    }

    case 'addFood': {
      const { date, mealType, food } = event
      const existing = await db.collection('diet_records')
        .where({ userId: OPENID, date, mealType })
        .get()

      if (existing.data.length > 0) {
        const record = existing.data[0]
        const newFoods = [...record.foods, food]
        const totals = calcTotals(newFoods)
        await db.collection('diet_records').doc(record._id).update({
          data: { foods: newFoods, ...totals }
        })
        return { data: { ...record, foods: newFoods, ...totals } }
      }

      const totals = calcTotals([food])
      const res = await db.collection('diet_records').add({
        data: {
          userId: OPENID,
          date,
          mealType,
          foods: [food],
          ...totals,
          createdAt: db.serverDate()
        }
      })
      return { data: { _id: res._id, userId: OPENID, date, mealType, foods: [food], ...totals } }
    }

    case 'removeFood': {
      const { recordId, foodIndex } = event
      const record = await db.collection('diet_records').doc(recordId).get()
      const newFoods = record.data.foods.filter((_, i) => i !== foodIndex)
      const totals = calcTotals(newFoods)
      await db.collection('diet_records').doc(recordId).update({
        data: { foods: newFoods, ...totals }
      })
      return { data: { ...record.data, foods: newFoods, ...totals } }
    }

    case 'searchFood': {
      const { keyword } = event
      let query = db.collection('food_library')
      if (keyword) {
        query = query.where({
          name: db.RegExp({ regexp: keyword, options: 'i' })
        })
      }
      const res = await query.limit(30).get()
      return { data: res.data }
    }

    case 'getDailySummary': {
      const { date } = event
      const res = await db.collection('diet_records')
        .where({ userId: OPENID, date })
        .get()

      const summary = { calories: 0, protein: 0, carbs: 0, fat: 0 }
      res.data.forEach(r => {
        summary.calories += r.totalCalories || 0
        summary.protein += r.totalProtein || 0
        summary.carbs += r.totalCarbs || 0
        summary.fat += r.totalFat || 0
      })
      return { data: summary }
    }

    default:
      return { error: 'Unknown action' }
  }
}

function calcTotals(foods) {
  return {
    totalCalories: foods.reduce((s, f) => s + (f.calories || 0), 0),
    totalProtein: foods.reduce((s, f) => s + (f.protein || 0), 0),
    totalCarbs: foods.reduce((s, f) => s + (f.carbs || 0), 0),
    totalFat: foods.reduce((s, f) => s + (f.fat || 0), 0)
  }
}
```

- [ ] **步骤 4：创建 checkin 云函数**

`cloud/functions/checkin/index.js`：

```js
const cloud = require('wx-server-sdk')
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV })
const db = cloud.database()
const _ = db.command

exports.main = async (event) => {
  const { OPENID } = cloud.getWXContext()
  const { action } = event

  switch (action) {
    case 'checkin': {
      const { weight, exerciseMinutes, exerciseType, note, date } = event
      const existing = await db.collection('checkins')
        .where({ userId: OPENID, date })
        .get()

      if (existing.data.length > 0) {
        await db.collection('checkins').doc(existing.data[0]._id).update({
          data: { weight, exerciseMinutes, exerciseType, note }
        })
        return { data: { ...existing.data[0], weight, exerciseMinutes, exerciseType, note } }
      }

      const res = await db.collection('checkins').add({
        data: {
          userId: OPENID,
          date,
          weight,
          exerciseMinutes,
          exerciseType,
          note,
          createdAt: db.serverDate()
        }
      })
      return { data: { _id: res._id, userId: OPENID, date, weight, exerciseMinutes, exerciseType, note } }
    }

    case 'getHistory': {
      const { month } = event
      const res = await db.collection('checkins')
        .where({
          userId: OPENID,
          date: db.RegExp({ regexp: `^${month}`, options: '' })
        })
        .orderBy('date', 'desc')
        .get()
      return { data: res.data }
    }

    case 'getStats': {
      const all = await db.collection('checkins')
        .where({ userId: OPENID })
        .orderBy('date', 'desc')
        .get()

      const dates = all.data.map(c => c.date)
      const now = new Date()
      const thisMonth = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}`
      const monthDays = dates.filter(d => d.startsWith(thisMonth)).length

      let streak = 0
      const today = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')}`
      let checkDate = today
      while (dates.includes(checkDate)) {
        streak++
        const d = new Date(checkDate)
        d.setDate(d.getDate() - 1)
        checkDate = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`
      }

      return { data: { streak, monthDays, totalDays: dates.length } }
    }

    default:
      return { error: 'Unknown action' }
  }
}
```

---

## 任务 14：种子数据

**文件：**
- 创建：`cloud/functions/seed/index.js`

- [ ] **步骤 1：创建种子数据云函数**

```js
const cloud = require('wx-server-sdk')
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV })
const db = cloud.database()

const trainingPlans = [
  {
    category: 'chest',
    name: '胸部塑形训练',
    duration: 40,
    difficulty: 'medium',
    exercises: [
      { name: '标准俯卧撑', description: '双手与肩同宽，身体保持一条直线', sets: 4, reps: 15, gifUrl: '', restSeconds: 60 },
      { name: '宽距俯卧撑', description: '双手距离比肩宽，更多刺激胸肌外侧', sets: 3, reps: 12, gifUrl: '', restSeconds: 60 },
      { name: '窄距俯卧撑', description: '双手靠近，更多刺激胸肌内侧和三头肌', sets: 3, reps: 10, gifUrl: '', restSeconds: 60 },
      { name: '上斜俯卧撑', description: '脚放高处，更多刺激上胸', sets: 3, reps: 12, gifUrl: '', restSeconds: 60 },
      { name: '仰卧哑铃飞鸟', description: '躺在平凳上，双臂向两侧打开再合拢', sets: 3, reps: 12, gifUrl: '', restSeconds: 60 }
    ]
  },
  {
    category: 'back',
    name: '背部力量训练',
    duration: 45,
    difficulty: 'medium',
    exercises: [
      { name: '引体向上', description: '正手握杠，拉至下巴过杠', sets: 4, reps: 8, gifUrl: '', restSeconds: 90 },
      { name: '反向划船', description: '身体斜躺在杠下，拉向胸部', sets: 3, reps: 12, gifUrl: '', restSeconds: 60 },
      { name: '哑铃划船', description: '单臂支撑，另一手持哑铃上拉', sets: 3, reps: 12, gifUrl: '', restSeconds: 60 },
      { name: '超人式', description: '俯卧，同时抬起四肢保持2秒', sets: 3, reps: 15, gifUrl: '', restSeconds: 45 }
    ]
  },
  {
    category: 'leg',
    name: '腿部燃脂训练',
    duration: 50,
    difficulty: 'hard',
    exercises: [
      { name: '深蹲', description: '双脚与肩同宽，蹲至大腿平行地面', sets: 4, reps: 15, gifUrl: '', restSeconds: 60 },
      { name: '弓步蹲', description: '前后脚交替，后膝接近地面', sets: 3, reps: 12, gifUrl: '', restSeconds: 60 },
      { name: '罗马尼亚硬拉', description: '微屈膝，髋关节后推，感受大腿后侧拉伸', sets: 3, reps: 12, gifUrl: '', restSeconds: 60 },
      { name: '臀桥', description: '仰卧屈膝，臀部发力上抬', sets: 3, reps: 20, gifUrl: '', restSeconds: 45 },
      { name: '小腿提踵', description: '站立，脚跟抬起再放下', sets: 4, reps: 20, gifUrl: '', restSeconds: 30 }
    ]
  },
  {
    category: 'shoulder',
    name: '肩部塑形训练',
    duration: 35,
    difficulty: 'easy',
    exercises: [
      { name: '哑铃推举', description: '坐姿或站姿，将哑铃从肩部推至头顶', sets: 4, reps: 12, gifUrl: '', restSeconds: 60 },
      { name: '侧平举', description: '双臂向两侧抬起至与肩平齐', sets: 3, reps: 15, gifUrl: '', restSeconds: 45 },
      { name: '前平举', description: '双臂向前抬起至与肩平齐', sets: 3, reps: 12, gifUrl: '', restSeconds: 45 },
      { name: '俯身飞鸟', description: '俯身，双臂向两侧展开', sets: 3, reps: 15, gifUrl: '', restSeconds: 45 }
    ]
  },
  {
    category: 'hiit',
    name: 'HIIT 全身燃脂',
    duration: 25,
    difficulty: 'hard',
    exercises: [
      { name: '开合跳', description: '跳起时双脚打开双臂上举', sets: 3, reps: 30, gifUrl: '', restSeconds: 30 },
      { name: '高抬腿', description: '原地跑步，膝盖尽量抬高', sets: 3, reps: 30, gifUrl: '', restSeconds: 30 },
      { name: '波比跳', description: '蹲下-跳回-俯卧撑-跳起', sets: 3, reps: 10, gifUrl: '', restSeconds: 60 },
      { name: '登山者', description: '俯卧撑姿势，双腿交替前收', sets: 3, reps: 20, gifUrl: '', restSeconds: 30 },
      { name: '深蹲跳', description: '深蹲后爆发跳起', sets: 3, reps: 12, gifUrl: '', restSeconds: 45 }
    ]
  }
]

const foods = [
  { name: '米饭', category: '主食', calories: 116, protein: 2.6, carbs: 25.9, fat: 0.3, unit: '碗', unitWeight: 150 },
  { name: '面条', category: '主食', calories: 110, protein: 3.5, carbs: 22, fat: 0.5, unit: '碗', unitWeight: 200 },
  { name: '馒头', category: '主食', calories: 221, protein: 7, carbs: 44, fat: 1.1, unit: '个', unitWeight: 100 },
  { name: '全麦面包', category: '主食', calories: 246, protein: 9, carbs: 46, fat: 3.4, unit: '片', unitWeight: 35 },
  { name: '红薯', category: '主食', calories: 86, protein: 1.6, carbs: 20, fat: 0.1, unit: '个', unitWeight: 200 },
  { name: '燕麦', category: '主食', calories: 367, protein: 13.5, carbs: 66, fat: 6.5, unit: '碗', unitWeight: 40 },
  { name: '鸡胸肉', category: '肉类', calories: 133, protein: 31, carbs: 0, fat: 1.2, unit: '块', unitWeight: 150 },
  { name: '牛肉', category: '肉类', calories: 125, protein: 26, carbs: 0, fat: 2.5, unit: '份', unitWeight: 100 },
  { name: '猪里脊', category: '肉类', calories: 155, protein: 20, carbs: 0, fat: 8, unit: '份', unitWeight: 100 },
  { name: '鱼肉', category: '肉类', calories: 96, protein: 18, carbs: 0, fat: 2.5, unit: '份', unitWeight: 150 },
  { name: '虾仁', category: '肉类', calories: 87, protein: 18, carbs: 1.5, fat: 0.7, unit: '份', unitWeight: 100 },
  { name: '鸡蛋', category: '蛋类', calories: 72, protein: 6.3, carbs: 0.5, fat: 5, unit: '个', unitWeight: 50 },
  { name: '蛋白', category: '蛋类', calories: 17, protein: 3.6, carbs: 0.2, fat: 0.1, unit: '个', unitWeight: 33 },
  { name: '豆腐', category: '蛋类', calories: 73, protein: 8, carbs: 1.5, fat: 3.5, unit: '块', unitWeight: 150 },
  { name: '西兰花', category: '蔬菜', calories: 34, protein: 4.3, carbs: 4.3, fat: 0.4, unit: '份', unitWeight: 150 },
  { name: '菠菜', category: '蔬菜', calories: 23, protein: 2.9, carbs: 2.3, fat: 0.4, unit: '份', unitWeight: 100 },
  { name: '番茄', category: '蔬菜', calories: 18, protein: 0.9, carbs: 3.5, fat: 0.2, unit: '个', unitWeight: 150 },
  { name: '黄瓜', category: '蔬菜', calories: 15, protein: 0.7, carbs: 2.9, fat: 0.1, unit: '根', unitWeight: 200 },
  { name: '生菜', category: '蔬菜', calories: 13, protein: 1.3, carbs: 1.5, fat: 0.2, unit: '份', unitWeight: 100 },
  { name: '胡萝卜', category: '蔬菜', calories: 37, protein: 0.8, carbs: 8.3, fat: 0.2, unit: '根', unitWeight: 100 },
  { name: '苹果', category: '水果', calories: 52, protein: 0.3, carbs: 13.5, fat: 0.2, unit: '个', unitWeight: 200 },
  { name: '香蕉', category: '水果', calories: 89, protein: 1.1, carbs: 22.5, fat: 0.3, unit: '根', unitWeight: 120 },
  { name: '橙子', category: '水果', calories: 47, protein: 0.9, carbs: 11.5, fat: 0.1, unit: '个', unitWeight: 200 },
  { name: '蓝莓', category: '水果', calories: 57, protein: 0.7, carbs: 14, fat: 0.3, unit: '盒', unitWeight: 125 },
  { name: '葡萄', category: '水果', calories: 69, protein: 0.7, carbs: 17, fat: 0.2, unit: '串', unitWeight: 200 },
  { name: '牛奶', category: '饮品', calories: 42, protein: 3.4, carbs: 5, fat: 1, unit: '杯', unitWeight: 250 },
  { name: '酸奶', category: '饮品', calories: 72, protein: 3.6, carbs: 10, fat: 2, unit: '杯', unitWeight: 200 },
  { name: '豆浆', category: '饮品', calories: 31, protein: 2.9, carbs: 1.6, fat: 1.6, unit: '杯', unitWeight: 300 },
  { name: '黑咖啡', category: '饮品', calories: 2, protein: 0.1, carbs: 0, fat: 0, unit: '杯', unitWeight: 200 },
  { name: '绿茶', category: '饮品', calories: 1, protein: 0, carbs: 0.2, fat: 0, unit: '杯', unitWeight: 250 },
  { name: '坚果', category: '零食', calories: 578, protein: 21, carbs: 17, fat: 49, unit: '把', unitWeight: 30 },
  { name: '蛋白棒', category: '零食', calories: 350, protein: 30, carbs: 30, fat: 10, unit: '根', unitWeight: 60 },
  { name: '黑巧克力', category: '零食', calories: 546, protein: 5, carbs: 60, fat: 31, unit: '块', unitWeight: 20 },
  { name: '牛肉干', category: '零食', calories: 550, protein: 45, carbs: 20, fat: 28, unit: '份', unitWeight: 50 },
  { name: '全脂芝士', category: '零食', calories: 350, protein: 25, carbs: 2, fat: 28, unit: '片', unitWeight: 30 }
]

const aiSuggestions = [
  '坚持每天运动 30 分钟，配合合理饮食，你会看到变化的！',
  '减脂的关键是热量缺口，今天也要控制好饮食哦。',
  '蛋白质是减脂的好朋友，每餐都别忘了补充。',
  '多喝水！每天至少 2L，帮助代谢和排毒。',
  '今天试试 HIIT 训练吧，高效燃脂！',
  '早睡早起也是减脂的一部分，保证 7-8 小时睡眠。',
  '蔬菜占每餐的一半，增加饱腹感又低卡。',
  '训练后 30 分钟内补充蛋白质，帮助肌肉恢复。',
  '减脂不是节食，是学会更聪明地吃。',
  '记录饮食是减脂的第一步，坚持打卡！'
]

exports.main = async () => {
  const results = { training: 0, food: 0, suggestions: 0 }

  // 种子训练计划
  const trainingCol = db.collection('training_plans')
  const existingTraining = await trainingCol.count()
  if (existingTraining.total === 0) {
    for (const plan of trainingPlans) {
      await trainingCol.add({ data: plan })
      results.training++
    }
  }

  // 种子食物库
  const foodCol = db.collection('food_library')
  const existingFood = await foodCol.count()
  if (existingFood.total === 0) {
    for (const food of foods) {
      await foodCol.add({ data: food })
      results.food++
    }
  }

  return { success: true, data: results }
}
```

---

## 任务 15：README 和收尾

**文件：**
- 创建：`README.md`

- [ ] **步骤 1：创建 README.md**

```markdown
# AI 健身减脂助手

面向年轻人的智能健身减脂微信小程序。

## 功能

- 首页：今日数据、进度环、AI 建议
- 训练：分类浏览、动作详情、GIF 演示
- 饮食：四餐记录、营养统计、食物库搜索
- 我的：个人资料、打卡日历、历史记录
- 打卡：每日体重、运动记录

## 技术栈

- 前端：UniApp + Vue3 + Pinia
- 后端：微信云开发（云函数 + 云数据库）
- 数据库：MongoDB（云数据库）

## 快速开始

### 1. 安装依赖

```bash
npm install
```

### 2. 配置云开发

1. 在微信公众平台创建小程序
2. 开通云开发，获取环境 ID
3. 修改 `src/App.vue` 中的 `env` 为你的环境 ID

### 3. 上传云函数

在微信开发者工具中：
1. 右键 `cloud/functions` 目录
2. 选择「上传并部署：云端安装依赖」
3. 逐个上传所有云函数

### 4. 初始化种子数据

在云开发控制台调用 `seed` 云函数，或在小程序中调用：

```js
wx.cloud.callFunction({ name: 'seed' })
```

### 5. 开发运行

```bash
npm run dev:mp-weixin
```

用微信开发者工具打开 `dist/dev/mp-weixin` 目录。

## 目录结构

```
src/
├── pages/          # 页面
├── components/     # 公共组件
├── store/          # Pinia 状态管理
├── api/            # 云函数调用封装
├── utils/          # 工具函数
└── static/         # 静态资源

cloud/functions/    # 云函数
```

## UI 主题

- 背景色：#1A1A2E
- 卡片色：#16213E
- 强调色：#00F5A0（荧光绿）
- 文字色：#E0E0E0
```

- [ ] **步骤 2：运行验证**

```bash
npm run dev:mp-weixin
```

预期：编译成功，在微信开发者工具中可正常预览

- [ ] **步骤 3：Commit**

```bash
git add -A
git commit -m "feat: AI 健身减脂助手 MVP v1.0"
```


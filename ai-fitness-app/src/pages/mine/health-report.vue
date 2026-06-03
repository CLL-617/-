<template>
  <view class="report-page" :style="themeStore.pageStyle">
    <view class="report-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">健康报告</text>
      </view>
      <view class="period-tabs">
        <view class="period-tab" :class="{ active: period === 'week' }" @click="switchPeriod('week')">
          <text>本周</text>
        </view>
        <view class="period-tab" :class="{ active: period === 'month' }" @click="switchPeriod('month')">
          <text>本月</text>
        </view>
      </view>
    </view>

    <!-- Overall Score -->
    <view class="score-card animate-fade-in-up delay-1">
      <view class="score-ring-wrap">
        <canvas canvas-id="scoreRing" id="scoreRing" class="score-canvas"></canvas>
        <view class="score-center">
          <text class="score-num">{{ score }}</text>
          <text class="score-label">综合评分</text>
        </view>
      </view>
      <text class="score-tip">{{ scoreTip }}</text>
    </view>

    <!-- Weight Trend -->
    <view class="trend-card animate-fade-in-up delay-2">
      <text class="card-title">体重趋势</text>
      <view v-if="weightData.length >= 2" class="chart-area">
        <LineChart :data="weightData" unit="kg" :height="180" />
      </view>
      <view class="trend-info">
        <view class="trend-item">
          <text class="trend-value" :class="{ down: weightChange < 0, up: weightChange > 0 }">
            {{ weightChange > 0 ? '+' : '' }}{{ weightChange }}kg
          </text>
          <text class="trend-label">{{ period === 'week' ? '本周' : '本月' }}变化</text>
        </view>
        <view class="trend-divider"></view>
        <view class="trend-item">
          <text class="trend-value">{{ latestWeight }}kg</text>
          <text class="trend-label">最新体重</text>
        </view>
      </view>
    </view>

    <!-- Stats Grid -->
    <view class="stats-grid animate-fade-in-up delay-3">
      <view class="stat-card">
        <text class="stat-icon">🏋️</text>
        <text class="stat-num">{{ workoutCount }}</text>
        <text class="stat-label">训练次数</text>
      </view>
      <view class="stat-card">
        <text class="stat-icon">⏱</text>
        <text class="stat-num">{{ totalMinutes }}</text>
        <text class="stat-label">训练分钟</text>
      </view>
      <view class="stat-card">
        <text class="stat-icon">🔥</text>
        <text class="stat-num">{{ streak }}</text>
        <text class="stat-label">连续打卡</text>
      </view>
      <view class="stat-card">
        <text class="stat-icon">💧</text>
        <text class="stat-num">{{ waterDays }}</text>
        <text class="stat-label">饮水达标天数</text>
      </view>
    </view>

    <!-- Diet Compliance -->
    <view class="diet-card animate-fade-in-up delay-4">
      <text class="card-title">饮食达标率</text>
      <view class="compliance-bar">
        <view class="compliance-track">
          <view class="compliance-fill" :style="{ width: dietCompliance + '%' }"></view>
        </view>
        <text class="compliance-val">{{ dietCompliance }}%</text>
      </view>
      <view class="compliance-detail">
        <view class="cd-item">
          <text class="cd-val">{{ avgCalories }}</text>
          <text class="cd-label">日均热量 kcal</text>
        </view>
        <view class="cd-item">
          <text class="cd-val">{{ avgProtein }}g</text>
          <text class="cd-label">日均蛋白质</text>
        </view>
        <view class="cd-item">
          <text class="cd-val">{{ dietDays }}</text>
          <text class="cd-label">记录天数</text>
        </view>
      </view>
    </view>

    <!-- Suggestions -->
    <view class="suggest-card animate-fade-in-up delay-5">
      <text class="card-title">健康建议</text>
      <view class="suggest-list">
        <view class="suggest-item" v-for="(s, i) in suggestions" :key="i">
          <text class="suggest-dot">•</text>
          <text class="suggest-text">{{ s }}</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted, getCurrentInstance, watch } from 'vue'
import { useThemeStore } from '@/store/theme'
import { getCheckinHistory, getCheckinStats } from '@/api/checkin'
import { getDailySummary, getWaterHistory } from '@/api/diet'
import { getWorkoutLogs } from '@/api/workout'
import { formatDate } from '@/utils/date'
import LineChart from '@/components/LineChart.vue'

const themeStore = useThemeStore()
const period = ref('week')
const weightData = ref([])
const workoutCount = ref(0)
const totalMinutes = ref(0)
const streak = ref(0)
const waterDays = ref(0)
const avgCalories = ref(0)
const avgProtein = ref(0)
const dietDays = ref(0)
const dietCompliance = ref(0)

const weightChange = computed(() => {
  if (weightData.value.length < 2) return 0
  const first = weightData.value[0].value
  const last = weightData.value[weightData.value.length - 1].value
  return (last - first).toFixed(1)
})

const latestWeight = computed(() => {
  if (!weightData.value.length) return '--'
  return weightData.value[weightData.value.length - 1].value
})

const score = computed(() => {
  let s = 0
  if (workoutCount.value >= 3) s += 25
  else s += Math.round((workoutCount.value / 3) * 25)
  if (dietCompliance.value >= 80) s += 25
  else s += Math.round((dietCompliance.value / 80) * 25)
  if (streak.value >= 5) s += 25
  else s += Math.round((streak.value / 5) * 25)
  if (waterDays.value >= 5) s += 25
  else s += Math.round((waterDays.value / 5) * 25)
  return s
})

const scoreTip = computed(() => {
  if (score.value >= 90) return '状态极佳，继续保持！'
  if (score.value >= 70) return '表现不错，还有提升空间'
  if (score.value >= 50) return '还需努力，加油坚持'
  return '需要调整作息和习惯'
})

const suggestions = computed(() => {
  const list = []
  if (workoutCount.value < 3) list.push('建议每周至少运动 3 次，每次 30 分钟以上')
  if (dietCompliance.value < 60) list.push('饮食记录不够规律，建议每日三餐都记录')
  if (waterDays.value < 5) list.push('饮水达标天数偏少，建议每天饮水 2000ml')
  if (streak.value < 3) list.push('连续打卡天数较少，坚持每日打卡形成习惯')
  if (parseFloat(weightChange.value) > 0) list.push('体重有上升趋势，注意控制饮食热量')
  if (!list.length) list.push('各项指标都很棒，继续保持健康的生活方式！')
  return list
})

onMounted(async () => {
  await loadData()
  drawScoreRing()
})

watch(period, async () => {
  await loadData()
  drawScoreRing()
})

function switchPeriod(p) {
  period.value = p
}

async function loadData() {
  const days = period.value === 'week' ? 7 : 30
  const months = []
  const now = new Date()
  const monthCount = period.value === 'week' ? 1 : 2
  for (let i = 0; i < monthCount; i++) {
    const d = new Date(now.getFullYear(), now.getMonth() - i, 1)
    months.push(formatDate(d, 'YYYY-MM'))
  }

  // Weight data
  const allCheckins = []
  for (const month of months) {
    const res = await getCheckinHistory(month)
    if (res?.data) allCheckins.push(...res.data)
  }
  allCheckins.sort((a, b) => a.date.localeCompare(b.date))
  const sliced = allCheckins.slice(-days)
  weightData.value = sliced.filter(r => r.weight).map(r => ({ label: r.date, value: r.weight }))

  // Stats
  const statsRes = await getCheckinStats()
  if (statsRes?.data) {
    streak.value = statsRes.data.streak || 0
  }

  // Workout logs
  const logsRes = await getWorkoutLogs(1, 100)
  if (logsRes?.data) {
    const cutoff = new Date()
    cutoff.setDate(cutoff.getDate() - days)
    const cutoffStr = formatDate(cutoff)
    const recent = logsRes.data.filter(l => l.date >= cutoffStr)
    workoutCount.value = recent.length
    totalMinutes.value = recent.reduce((s, l) => s + (l.duration || 0), 0)
  }

  // Water
  const waterRes = await getWaterHistory(days)
  if (waterRes?.data) {
    waterDays.value = waterRes.data.filter(d => d.total >= 2000).length
  }

  // Diet compliance
  let totalCal = 0, totalPro = 0, calDays = 0
  for (const day of sliced) {
    const ds = await getDailySummary(day.date)
    if (ds?.data && ds.data.calories > 0) {
      totalCal += ds.data.calories
      totalPro += ds.data.protein
      calDays++
    }
  }
  dietDays.value = calDays
  avgCalories.value = calDays ? Math.round(totalCal / calDays) : 0
  avgProtein.value = calDays ? Math.round(totalPro / calDays) : 0
  dietCompliance.value = days ? Math.round((calDays / days) * 100) : 0
}

function drawScoreRing() {
  const ctx = wx.createCanvasContext('scoreRing', getCurrentInstance())
  const size = 180
  const cx = size / 2
  const cy = size / 2
  const radius = 72
  const lineWidth = 10

  ctx.clearRect(0, 0, size, size)

  ctx.beginPath()
  ctx.arc(cx, cy, radius, 0, 2 * Math.PI)
  ctx.setStrokeStyle('rgba(255, 255, 255, 0.08)')
  ctx.setLineWidth(lineWidth)
  ctx.setLineCap('round')
  ctx.stroke()

  const angle = (score.value / 100) * 2 * Math.PI
  ctx.beginPath()
  ctx.arc(cx, cy, radius, -Math.PI / 2, -Math.PI / 2 + angle)
  ctx.setStrokeStyle('rgba(255, 255, 255, 0.85)')
  ctx.setLineWidth(lineWidth)
  ctx.setLineCap('round')
  ctx.stroke()

  ctx.draw()
}

function goBack() {
  uni.navigateBack()
}
</script>

<style lang="scss" scoped>
.report-page { @extend %page-container; }
.report-header { margin-bottom: 24rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; margin-bottom: 24rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }
.period-tabs { display: flex; gap: 12rpx; }
.period-tab {
  padding: 12rpx 32rpx;
  border-radius: 32rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  font-size: $font-caption;
  color: $text-secondary;
  transition: all 0.3s ease;
}
.period-tab.active {
  background: $gradient-accent;
  color: $bg-primary;
  font-weight: 600;
  border-color: transparent;
}

.score-card {
  @extend %card-glow;
  margin-bottom: $card-gap;
  display: flex;
  flex-direction: column;
  align-items: center;
}
.score-ring-wrap {
  position: relative;
  width: 180px;
  height: 180px;
}
.score-canvas { width: 180px; height: 180px; }
.score-center {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  text-align: center;
}
.score-num {
  font-size: 64rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.score-label { font-size: $font-caption; color: $text-muted; display: block; }
.score-tip { font-size: $font-body; color: $text-secondary; margin-top: 16rpx; }

.trend-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.card-title { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; margin-bottom: 20rpx; }
.chart-area { margin: 0 -16rpx 20rpx; }
.trend-info {
  display: flex;
  align-items: center;
  justify-content: space-around;
  padding-top: 20rpx;
  border-top: 1rpx solid rgba(255, 255, 255, 0.06);
}
.trend-item { text-align: center; }
.trend-value {
  font-size: 40rpx;
  font-weight: 700;
  color: $text-primary;
  display: block;
}
.trend-value.down { color: #81C784; }
.trend-value.up { color: #FF8A65; }
.trend-label { font-size: $font-caption; color: $text-muted; display: block; margin-top: 4rpx; }
.trend-divider { width: 1rpx; height: 48rpx; background: rgba(255, 255, 255, 0.06); }

.stats-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16rpx;
  margin-bottom: $card-gap;
}
.stat-card {
  @extend %card-glow;
  text-align: center;
  margin-bottom: 0;
}
.stat-icon { font-size: 40rpx; display: block; margin-bottom: 8rpx; }
.stat-num {
  font-size: 44rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.stat-label { font-size: $font-caption; color: $text-muted; display: block; margin-top: 4rpx; }

.diet-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.compliance-bar { display: flex; align-items: center; gap: 16rpx; margin-bottom: 24rpx; }
.compliance-track {
  flex: 1;
  height: 16rpx;
  background: rgba(255, 255, 255, 0.06);
  border-radius: 8rpx;
  overflow: hidden;
}
.compliance-fill {
  height: 100%;
  background: $gradient-accent;
  border-radius: 8rpx;
  transition: width 0.5s ease;
  box-shadow: 0 0 8rpx rgba(255, 255, 255, 0.3);
}
.compliance-val {
  font-size: 36rpx;
  font-weight: 700;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  min-width: 80rpx;
  text-align: right;
}
.compliance-detail { display: flex; justify-content: space-around; }
.cd-item { text-align: center; }
.cd-val { font-size: 32rpx; font-weight: 700; color: $text-primary; display: block; }
.cd-label { font-size: $font-caption; color: $text-muted; display: block; margin-top: 4rpx; }

.suggest-card {
  @extend %card-glow;
  margin-bottom: $card-gap;
}
.suggest-list { display: flex; flex-direction: column; gap: 16rpx; }
.suggest-item { display: flex; gap: 12rpx; align-items: flex-start; }
.suggest-dot { color: $accent; font-size: $font-body; line-height: 1.6; }
.suggest-text { font-size: $font-body; color: $text-secondary; line-height: 1.6; flex: 1; }
</style>

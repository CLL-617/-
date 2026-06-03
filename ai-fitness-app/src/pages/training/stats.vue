<template>
  <view class="stats-page" :style="themeStore.pageStyle">
    <view class="stats-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">训练统计</text>
      </view>
    </view>

    <!-- Summary Cards -->
    <view class="summary-row animate-fade-in-up delay-1">
      <view class="sum-card">
        <text class="sum-num">{{ totalWorkouts }}</text>
        <text class="sum-label">总训练次数</text>
      </view>
      <view class="sum-card">
        <text class="sum-num">{{ totalHours }}</text>
        <text class="sum-label">总训练小时</text>
      </view>
      <view class="sum-card">
        <text class="sum-num">{{ streak }}</text>
        <text class="sum-label">连续打卡天</text>
      </view>
    </view>

    <!-- Weekly Frequency Chart -->
    <view class="chart-card animate-fade-in-up delay-2">
      <text class="card-title">近 8 周训练频次</text>
      <view class="freq-chart">
        <view class="freq-bar" v-for="w in weekFreq" :key="w.label">
          <view class="freq-bg">
            <view class="freq-fill" :style="{ height: (w.count / maxFreq) * 100 + '%' }"></view>
          </view>
          <text class="freq-count">{{ w.count }}</text>
          <text class="freq-label">{{ w.label }}</text>
        </view>
      </view>
    </view>

    <!-- Body Part Distribution -->
    <view class="dist-card animate-fade-in-up delay-3">
      <text class="card-title">训练部位分布</text>
      <view class="dist-list">
        <view class="dist-item" v-for="d in bodyDist" :key="d.part">
          <view class="dist-left">
            <text class="dist-icon">{{ d.icon }}</text>
            <text class="dist-name">{{ d.part }}</text>
          </view>
          <view class="dist-bar-wrap">
            <view class="dist-bar-track">
              <view class="dist-bar-fill" :style="{ width: d.percent + '%' }"></view>
            </view>
            <text class="dist-percent">{{ d.percent }}%</text>
          </view>
        </view>
      </view>
      <view class="empty-hint" v-if="!bodyDist.length">
        <text class="empty-text">暂无训练数据</text>
      </view>
    </view>

    <!-- Recent Workouts -->
    <view class="recent-card animate-fade-in-up delay-4">
      <text class="card-title">最近训练</text>
      <view class="recent-list">
        <view class="recent-item" v-for="log in recentLogs" :key="log._id">
          <view class="recent-left">
            <text class="recent-name">{{ log.planName }}</text>
            <text class="recent-date">{{ log.date }}</text>
          </view>
          <view class="recent-right">
            <text class="recent-dur">{{ formatDuration(log.duration) }}</text>
            <text class="recent-ex">{{ log.exerciseCount }}个动作</text>
          </view>
        </view>
      </view>
      <view class="empty-hint" v-if="!recentLogs.length">
        <text class="empty-text">还没有训练记录</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { getCheckinStats } from '@/api/checkin'
import { getWorkoutLogs } from '@/api/workout'
import { formatDate } from '@/utils/date'
import { useThemeStore } from '@/store/theme'

const themeStore = useThemeStore()
const totalWorkouts = ref(0)
const totalHours = ref(0)
const streak = ref(0)
const allLogs = ref([])
const recentLogs = ref([])
const weekFreq = ref([])

const maxFreq = computed(() => {
  return Math.max(...weekFreq.value.map(w => w.count), 1)
})

const bodyDist = computed(() => {
  if (!allLogs.value.length) return []
  const partMap = {}
  const partIcons = {
    '胸': '💪', '背': '🔙', '腿': '🦵', '肩': '🤸',
    '臂': '💪', '核心': '🎯', '全身': '🏃', '有氧': '❤️'
  }

  allLogs.value.forEach(log => {
    if (log.exercises) {
      log.exercises.forEach(ex => {
        const name = ex.name || ''
        let part = '其他'
        if (/胸|卧推|飞鸟|推/.test(name)) part = '胸'
        else if (/背|划|引体|拉/.test(name)) part = '背'
        else if (/腿|蹲|弓步|股/.test(name)) part = '腿'
        else if (/肩|举|侧平/.test(name)) part = '肩'
        else if (/臂|弯举|三头|二头/.test(name)) part = '臂'
        else if (/核心|腹|平板|卷腹/.test(name)) part = '核心'
        else if (/跑|跳|HIIT|有氧|波比/.test(name)) part = '有氧'
        partMap[part] = (partMap[part] || 0) + 1
      })
    }
  })

  const total = Object.values(partMap).reduce((s, v) => s + v, 0) || 1
  return Object.entries(partMap)
    .map(([part, count]) => ({
      part,
      icon: partIcons[part] || '💪',
      count,
      percent: Math.round((count / total) * 100)
    }))
    .sort((a, b) => b.count - a.count)
})

onMounted(async () => {
  // Checkin stats
  const statsRes = await getCheckinStats()
  if (statsRes?.data) {
    streak.value = statsRes.data.streak || 0
  }

  // Workout logs
  const logsRes = await getWorkoutLogs(1, 200)
  if (logsRes?.data) {
    allLogs.value = logsRes.data
    totalWorkouts.value = logsRes.total || logsRes.data.length
    totalHours.value = (logsRes.data.reduce((s, l) => s + (l.duration || 0), 0) / 60).toFixed(1)
    recentLogs.value = logsRes.data.slice(0, 5)
  }

  // Weekly frequency
  buildWeekFreq()
})

function buildWeekFreq() {
  const now = new Date()
  const weeks = []
  for (let i = 7; i >= 0; i--) {
    const weekStart = new Date(now)
    weekStart.setDate(weekStart.getDate() - weekStart.getDay() - i * 7)
    const weekEnd = new Date(weekStart)
    weekEnd.setDate(weekEnd.getDate() + 6)
    const startStr = formatDate(weekStart)
    const endStr = formatDate(weekEnd)
    const count = allLogs.value.filter(l => l.date >= startStr && l.date <= endStr).length
    const label = `${weekStart.getMonth() + 1}/${weekStart.getDate()}`
    weeks.push({ label, count })
  }
  weekFreq.value = weeks
}

function formatDuration(min) {
  if (!min) return '0分'
  if (min >= 60) return `${Math.floor(min / 60)}时${min % 60}分`
  return `${min}分`
}

function goBack() {
  uni.navigateBack()
}
</script>

<style lang="scss" scoped>
.stats-page { @extend %page-container; }
.stats-header { margin-bottom: 24rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.summary-row {
  display: flex;
  gap: 16rpx;
  margin-bottom: $card-gap;
}
.sum-card {
  flex: 1;
  @extend %card-glow;
  text-align: center;
  margin-bottom: 0;
}
.sum-num {
  font-size: 44rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.sum-label { font-size: $font-caption; color: $text-muted; display: block; margin-top: 4rpx; }

.chart-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.card-title { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; margin-bottom: 24rpx; }
.freq-chart { display: flex; justify-content: space-between; align-items: flex-end; height: 200rpx; gap: 8rpx; }
.freq-bar { flex: 1; display: flex; flex-direction: column; align-items: center; gap: 6rpx; }
.freq-bg {
  width: 100%;
  height: 140rpx;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 8rpx;
  position: relative;
  overflow: hidden;
}
.freq-fill {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: $gradient-accent;
  border-radius: 8rpx;
  transition: height 0.5s ease;
  min-height: 4rpx;
}
.freq-count { font-size: 20rpx; font-weight: 600; color: $text-primary; }
.freq-label { font-size: 16rpx; color: $text-muted; }

.dist-card {
  @extend %card-glow;
  margin-bottom: $card-gap;
}
.dist-list { display: flex; flex-direction: column; gap: 20rpx; }
.dist-item { display: flex; align-items: center; gap: 16rpx; }
.dist-left { display: flex; align-items: center; gap: 12rpx; min-width: 120rpx; }
.dist-icon { font-size: 32rpx; }
.dist-name { font-size: $font-caption; color: $text-primary; }
.dist-bar-wrap { flex: 1; display: flex; align-items: center; gap: 12rpx; }
.dist-bar-track {
  flex: 1;
  height: 12rpx;
  background: rgba(255, 255, 255, 0.06);
  border-radius: 6rpx;
  overflow: hidden;
}
.dist-bar-fill {
  height: 100%;
  background: $gradient-accent;
  border-radius: 6rpx;
  transition: width 0.5s ease;
  box-shadow: 0 0 8rpx rgba(255, 255, 255, 0.3);
}
.dist-percent { font-size: $font-caption; color: $text-secondary; min-width: 60rpx; text-align: right; }

.recent-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.recent-list { display: flex; flex-direction: column; gap: 16rpx; }
.recent-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20rpx;
  background: rgba(255, 255, 255, 0.03);
  border-radius: 12rpx;
}
.recent-name { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; }
.recent-date { font-size: $font-caption; color: $text-muted; display: block; margin-top: 4rpx; }
.recent-right { text-align: right; }
.recent-dur {
  font-size: 32rpx;
  font-weight: 700;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.recent-ex { font-size: $font-caption; color: $text-muted; display: block; margin-top: 4rpx; }

.empty-hint { padding: 48rpx 0; text-align: center; }
.empty-text { font-size: $font-caption; color: $text-muted; }
</style>

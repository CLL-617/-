<template>
  <view class="log-page" :style="themeStore.pageStyle">
    <view class="log-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">运动记录</text>
      </view>
    </view>

    <view class="stats-row animate-fade-in-up delay-1">
      <view class="stat-box">
        <text class="stat-num">{{ totalCount }}</text>
        <text class="stat-desc">总训练次数</text>
      </view>
      <view class="stat-box">
        <text class="stat-num">{{ totalMinutes }}</text>
        <text class="stat-desc">总训练分钟</text>
      </view>
    </view>

    <view v-if="logs.length === 0" class="empty-text animate-fade-in-up delay-2">暂无训练记录</view>

    <view class="log-list">
      <view class="log-card animate-fade-in-up" v-for="(log, i) in logs" :key="log._id" :style="{ animationDelay: (i * 0.06 + 0.2) + 's' }">
        <view class="log-header-row">
          <text class="log-name">{{ log.planName }}</text>
          <text class="log-date">{{ log.date }}</text>
        </view>
        <view class="log-meta">
          <view class="meta-item">
            <text class="meta-value">{{ formatDuration(log.duration) }}</text>
            <text class="meta-label">时长</text>
          </view>
          <view class="meta-divider"></view>
          <view class="meta-item">
            <text class="meta-value">{{ log.exerciseCount }}</text>
            <text class="meta-label">动作</text>
          </view>
          <view class="meta-divider"></view>
          <view class="meta-item">
            <text class="meta-value">{{ getTotalSets(log.exercises) }}</text>
            <text class="meta-label">总组数</text>
          </view>
        </view>
        <view class="log-exercises" v-if="log.exercises && log.exercises.length">
          <text class="exercise-tag" v-for="(ex, j) in log.exercises.slice(0, 3)" :key="j">{{ ex.name }}</text>
          <text class="exercise-more" v-if="log.exercises.length > 3">+{{ log.exercises.length - 3 }}</text>
        </view>
      </view>
    </view>

    <view v-if="hasMore" class="load-more" @click="loadMore">
      <text class="load-more-text">加载更多</text>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { getWorkoutLogs } from '@/api/workout'
import { useThemeStore } from '@/store/theme'

const themeStore = useThemeStore()
const logs = ref([])
const page = ref(1)
const total = ref(0)
const hasMore = computed(() => logs.value.length < total.value)

const totalCount = computed(() => total.value)
const totalMinutes = computed(() => {
  const mins = logs.value.reduce((sum, l) => sum + (l.duration || 0), 0)
  return mins
})

onMounted(() => {
  loadLogs()
})

async function loadLogs() {
  const res = await getWorkoutLogs(1, 20)
  if (res?.data) {
    logs.value = res.data
    total.value = res.total || 0
  }
}

async function loadMore() {
  page.value++
  const res = await getWorkoutLogs(page.value, 20)
  if (res?.data) {
    logs.value.push(...res.data)
  }
}

function formatDuration(mins) {
  if (mins < 1) return '<1分'
  return mins + '分钟'
}

function getTotalSets(exercises) {
  if (!exercises) return 0
  return exercises.reduce((sum, ex) => sum + (ex.sets || 0), 0)
}

function goBack() {
  uni.navigateBack()
}
</script>

<style lang="scss" scoped>
.log-page { @extend %page-container; }
.log-header { margin-bottom: 32rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.stats-row { display: flex; gap: $card-gap; margin-bottom: $card-gap; }
.stat-box {
  @extend %card-glow;
  flex: 1;
  text-align: center;
  position: relative;
  overflow: hidden;
}
.stat-num {
  font-size: 56rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.stat-desc { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 8rpx; }

.empty-text { font-size: $font-caption; color: $text-muted; text-align: center; padding: 80rpx 0; }

.log-list { display: flex; flex-direction: column; gap: $card-gap; }
.log-card {
  @extend %card-gradient;
  transition: all 0.3s ease;
}
.log-card:active { transform: scale(0.98); }
.log-header-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}
.log-name { font-size: $font-body; font-weight: 600; color: $text-primary; }
.log-date { font-size: $font-caption; color: $text-muted; }
.log-meta {
  display: flex;
  align-items: center;
  justify-content: space-around;
  margin-bottom: 20rpx;
}
.meta-item { text-align: center; }
.meta-value {
  font-size: 36rpx;
  font-weight: 700;
  color: $text-primary;
  display: block;
}
.meta-label { font-size: 20rpx; color: $text-muted; display: block; margin-top: 4rpx; }
.meta-divider { width: 1rpx; height: 48rpx; background: rgba(255, 255, 255, 0.08); }
.log-exercises { display: flex; gap: 12rpx; flex-wrap: wrap; }
.exercise-tag {
  font-size: 22rpx;
  color: $accent;
  background: $accent-dim;
  padding: 6rpx 16rpx;
  border-radius: 8rpx;
}
.exercise-more {
  font-size: 22rpx;
  color: $text-muted;
  padding: 6rpx 16rpx;
}

.load-more { text-align: center; padding: 32rpx 0; }
.load-more-text { font-size: $font-caption; color: $text-secondary; }
</style>

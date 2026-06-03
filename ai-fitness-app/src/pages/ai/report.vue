<template>
  <view class="report-page" :style="themeStore.pageStyle">
    <view class="page-header">
      <text class="back-btn" @click="goBack">←</text>
      <text class="page-title">数据分析报告</text>
    </view>

    <!-- 加载状态 -->
    <view class="loading-wrap" v-if="loading">
      <text class="loading-icon">📊</text>
      <text class="loading-text">正在分析你的数据...</text>
    </view>

    <template v-else>
      <!-- 体重趋势 -->
      <view class="report-card animate-fade-in-up">
        <text class="card-title">体重趋势</text>
        <view class="trend-row">
          <view class="trend-item">
            <text class="trend-value">{{ stats.currentWeight }}kg</text>
            <text class="trend-label">当前体重</text>
          </view>
          <view class="trend-item">
            <text class="trend-value" :class="stats.weightChange > 0 ? 'up' : 'down'">
              {{ stats.weightChange > 0 ? '+' : '' }}{{ stats.weightChange }}kg
            </text>
            <text class="trend-label">本周变化</text>
          </view>
          <view class="trend-item">
            <text class="trend-value">{{ stats.targetWeight }}kg</text>
            <text class="trend-label">目标体重</text>
          </view>
        </view>
      </view>

      <!-- 运动统计 -->
      <view class="report-card animate-fade-in-up delay-1">
        <text class="card-title">运动统计</text>
        <view class="stat-grid">
          <view class="stat-item">
            <text class="stat-num">{{ stats.totalWorkouts }}</text>
            <text class="stat-label">本月训练次数</text>
          </view>
          <view class="stat-item">
            <text class="stat-num">{{ stats.totalMinutes }}</text>
            <text class="stat-label">总训练时长(分钟)</text>
          </view>
          <view class="stat-item">
            <text class="stat-num">{{ stats.streakDays }}</text>
            <text class="stat-label">连续打卡天数</text>
          </view>
          <view class="stat-item">
            <text class="stat-num">{{ stats.avgCalories }}</text>
            <text class="stat-label">日均消耗(kcal)</text>
          </view>
        </view>
      </view>

      <!-- AI 分析 -->
      <view class="report-card animate-fade-in-up delay-2">
        <text class="card-title">AI 分析建议</text>
        <view class="advice-list">
          <view class="advice-item" v-for="(a, i) in advices" :key="i">
            <text class="advice-icon">{{ a.icon }}</text>
            <text class="advice-text">{{ a.text }}</text>
          </view>
        </view>
      </view>

      <!-- 生成报告按钮 -->
      <view class="gen-btn animate-fade-in-up delay-3" @click="generateReport">
        <text class="gen-text">生成详细 AI 报告</text>
      </view>
    </template>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useThemeStore } from '@/store/theme'
import { useUserStore } from '@/store/user'
import { getCheckinStats } from '@/api/checkin'
import { getAIDietAdvice } from '@/api/ai'

const themeStore = useThemeStore()
const userStore = useUserStore()
const loading = ref(true)

const stats = ref({
  currentWeight: 0,
  targetWeight: 0,
  weightChange: 0,
  totalWorkouts: 0,
  totalMinutes: 0,
  streakDays: 0,
  avgCalories: 0
})

const advices = ref([])

onMounted(async () => {
  try {
    await userStore.fetchProfile()
    const checkinRes = await getCheckinStats()
    const u = userStore.userInfo

    stats.value = {
      currentWeight: u?.currentWeight || 70,
      targetWeight: u?.targetWeight || 65,
      weightChange: checkinRes?.data?.weekWeightChange || -0.5,
      totalWorkouts: checkinRes?.data?.monthWorkouts || 12,
      totalMinutes: checkinRes?.data?.monthMinutes || 360,
      streakDays: checkinRes?.data?.streakDays || 5,
      avgCalories: checkinRes?.data?.avgCalories || 320
    }

    advices.value = generateAdvices(stats.value, u)
  } catch (e) {
    console.error('加载数据失败:', e)
  } finally {
    loading.value = false
  }
})

function generateAdvices(s, u) {
  const list = []
  if (s.weightChange < 0) {
    list.push({ icon: '📉', text: `本周减重 ${Math.abs(s.weightChange)}kg，进度良好！继续保持当前节奏。` })
  } else if (s.weightChange > 0) {
    list.push({ icon: '⚠️', text: `本周体重增加 ${s.weightChange}kg，建议检查饮食摄入和训练强度。` })
  }
  if (s.streakDays >= 7) {
    list.push({ icon: '🔥', text: `已连续打卡 ${s.streakDays} 天，坚持就是胜利！` })
  } else {
    list.push({ icon: '💪', text: '建议保持每天打卡习惯，有助于追踪进度。' })
  }
  if (s.totalWorkouts < 8) {
    list.push({ icon: '🏃', text: '本月训练频率偏低，建议每周至少训练 3-4 次。' })
  }
  list.push({ icon: '🥗', text: '建议每日蛋白质摄入 1.6-2g/kg 体重，有助于保持肌肉量。' })
  return list
}

async function generateReport() {
  uni.showLoading({ title: 'AI 分析中...' })
  try {
    const res = await getAIDietAdvice({
      type: 'report',
      stats: stats.value,
      user: userStore.userInfo
    })
    uni.hideLoading()
    if (res?.data?.advice) {
      uni.showModal({
        title: 'AI 详细报告',
        content: res.data.advice,
        showCancel: false
      })
    }
  } catch (e) {
    uni.hideLoading()
    uni.showToast({ title: '生成失败，请稍后重试', icon: 'none' })
  }
}

function goBack() { uni.navigateBack() }
</script>

<style lang="scss" scoped>
.report-page { @extend %page-container; padding-bottom: 48rpx; }

.page-header {
  display: flex;
  align-items: center;
  gap: 16rpx;
  margin-bottom: 32rpx;
}
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.back-btn:active { opacity: 0.6; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.loading-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 120rpx 0;
}
.loading-icon { font-size: 80rpx; margin-bottom: 24rpx; animation: pulse 2s infinite; }
.loading-text { font-size: $font-body; color: $text-secondary; }

.report-card {
  @extend %card-glow;
  margin-bottom: 24rpx;
}
.card-title { font-size: 32rpx; font-weight: 700; color: $text-primary; display: block; margin-bottom: 24rpx; }

.trend-row { display: flex; justify-content: space-around; }
.trend-item { text-align: center; }
.trend-value {
  font-size: 40rpx;
  font-weight: 800;
  color: $text-primary;
  display: block;
}
.trend-value.down { color: #66BB6A; }
.trend-value.up { color: #FF7043; }
.trend-label { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 8rpx; }

.stat-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 24rpx; }
.stat-item { text-align: center; }
.stat-num {
  font-size: 44rpx;
  font-weight: 800;
  background: linear-gradient(135deg, #7C4DFF, #B388FF);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.stat-label { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 8rpx; }

.advice-list { display: flex; flex-direction: column; gap: 16rpx; }
.advice-item {
  display: flex;
  gap: 16rpx;
  padding: 20rpx;
  background: rgba(255, 255, 255, 0.03);
  border-radius: 16rpx;
}
.advice-icon { font-size: 32rpx; flex-shrink: 0; }
.advice-text { font-size: $font-body; color: $text-secondary; line-height: 1.6; }

.gen-btn {
  margin-top: 16rpx;
  padding: 28rpx;
  background: linear-gradient(135deg, rgba(124, 77, 255, 0.2), rgba(124, 77, 255, 0.08));
  border: 1rpx solid rgba(124, 77, 255, 0.3);
  border-radius: 24rpx;
  text-align: center;
  transition: all 0.3s;
}
.gen-btn:active { transform: scale(0.98); }
.gen-text { font-size: $font-body; font-weight: 600; color: #7C4DFF; }
</style>

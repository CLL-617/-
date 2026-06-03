<template>
  <view class="water-page" :style="themeStore.pageStyle">
    <view class="water-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">饮水记录</text>
      </view>
    </view>

    <!-- Progress Ring -->
    <view class="ring-card animate-fade-in-up delay-1">
      <view class="ring-wrap">
        <canvas canvas-id="waterRing" id="waterRing" class="ring-canvas"></canvas>
        <view class="ring-center">
          <text class="ring-value">{{ waterData.total || 0 }}</text>
          <text class="ring-unit">/ {{ target }}ml</text>
        </view>
      </view>
      <view class="ring-tip">
        <text class="tip-text" v-if="percent >= 100">今日饮水目标已达成!</text>
        <text class="tip-text" v-else>还差 {{ target - (waterData.total || 0) }}ml 达成目标</text>
      </view>
    </view>

    <!-- Quick Add -->
    <view class="quick-card animate-fade-in-up delay-2">
      <text class="card-title">快速添加</text>
      <view class="quick-btns">
        <view class="quick-btn" v-for="amt in quickAmounts" :key="amt" @click="addWater(amt)">
          <text class="quick-icon">💧</text>
          <text class="quick-val">{{ amt }}ml</text>
        </view>
      </view>
      <view class="custom-row">
        <input class="custom-input" type="digit" v-model="customAmount" placeholder="自定义毫升" />
        <view class="custom-btn" @click="addCustom">
          <text class="custom-btn-text">添加</text>
        </view>
      </view>
    </view>

    <!-- Today Logs -->
    <view class="log-card animate-fade-in-up delay-3" v-if="waterData.logs && waterData.logs.length">
      <text class="card-title">今日记录</text>
      <view class="log-list">
        <view class="log-item" v-for="(log, i) in waterData.logs" :key="i">
          <text class="log-icon">💧</text>
          <text class="log-amount">+{{ log.amount }}ml</text>
          <text class="log-time">{{ log.time }}</text>
        </view>
      </view>
    </view>

    <!-- Weekly History -->
    <view class="history-card animate-fade-in-up delay-4" v-if="weekData.length">
      <text class="card-title">近7天饮水</text>
      <view class="week-bars">
        <view class="day-bar" v-for="d in weekData" :key="d.date">
          <view class="bar-bg">
            <view class="bar-fill" :style="{ height: Math.min((d.total / target) * 100, 100) + '%' }"></view>
          </view>
          <text class="bar-val">{{ d.total >= 1000 ? (d.total / 1000).toFixed(1) + 'L' : d.total + 'ml' }}</text>
          <text class="bar-date">{{ d.date.slice(5) }}</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted, getCurrentInstance } from 'vue'
import { getToday } from '@/utils/date'
import { addWater as addWaterApi, getWater, getWaterHistory } from '@/api/diet'
import { useThemeStore } from '@/store/theme'

const themeStore = useThemeStore()
const target = ref(2000)
const waterData = ref({ total: 0, logs: [] })
const weekData = ref([])
const customAmount = ref('')
const quickAmounts = [150, 250, 350, 500]

const percent = computed(() => {
  return Math.min(((waterData.value.total || 0) / target.value) * 100, 100)
})

onMounted(async () => {
  await loadToday()
  await loadWeek()
})

async function loadToday() {
  const res = await getWater(getToday())
  if (res?.data) waterData.value = res.data
  drawRing()
}

async function loadWeek() {
  const res = await getWaterHistory(7)
  if (res?.data) weekData.value = res.data
}

async function addWater(amount) {
  const res = await addWaterApi(getToday(), amount)
  if (res?.data) {
    waterData.value = res.data
    drawRing()
    uni.showToast({ title: `+${amount}ml`, icon: 'success' })
  }
}

function addCustom() {
  const val = parseInt(customAmount.value)
  if (!val || val <= 0) {
    uni.showToast({ title: '请输入有效毫升数', icon: 'none' })
    return
  }
  addWater(val)
  customAmount.value = ''
}

function drawRing() {
  const ctx = wx.createCanvasContext('waterRing', getCurrentInstance())
  const size = 200
  const cx = size / 2
  const cy = size / 2
  const radius = 80
  const lineWidth = 12

  ctx.clearRect(0, 0, size, size)

  // Background ring
  ctx.beginPath()
  ctx.arc(cx, cy, radius, 0, 2 * Math.PI)
  ctx.setStrokeStyle('rgba(255, 255, 255, 0.08)')
  ctx.setLineWidth(lineWidth)
  ctx.setLineCap('round')
  ctx.stroke()

  // Progress ring
  const angle = (percent.value / 100) * 2 * Math.PI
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
.water-page { @extend %page-container; }
.water-header { margin-bottom: 24rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.ring-card {
  @extend %card-glow;
  margin-bottom: $card-gap;
  display: flex;
  flex-direction: column;
  align-items: center;
}
.ring-wrap {
  position: relative;
  width: 200px;
  height: 200px;
}
.ring-canvas {
  width: 200px;
  height: 200px;
}
.ring-center {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  text-align: center;
}
.ring-value {
  font-size: 56rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.ring-unit { font-size: $font-caption; color: $text-secondary; display: block; }
.ring-tip { margin-top: 16rpx; }
.tip-text { font-size: $font-caption; color: $text-muted; }

.quick-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.card-title { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; margin-bottom: 24rpx; }
.quick-btns {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16rpx;
  margin-bottom: 24rpx;
}
.quick-btn {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8rpx;
  padding: 24rpx 0;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 20rpx;
  transition: all 0.3s ease;
}
.quick-btn:active { background: rgba(255, 255, 255, 0.1); transform: scale(0.95); }
.quick-icon { font-size: 40rpx; }
.quick-val { font-size: $font-caption; color: $text-primary; }

.custom-row { display: flex; gap: 16rpx; }
.custom-input {
  flex: 1;
  height: 80rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 16rpx;
  padding: 0 24rpx;
  color: $text-primary;
  font-size: $font-body;
}
.custom-btn {
  width: 160rpx;
  height: 80rpx;
  background: $gradient-accent;
  border-radius: 40rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}
.custom-btn-text { font-size: $font-body; color: $bg-primary; font-weight: 700; }

.log-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.log-list { display: flex; flex-direction: column; gap: 16rpx; }
.log-item {
  display: flex;
  align-items: center;
  gap: 12rpx;
  padding: 16rpx;
  background: rgba(255, 255, 255, 0.03);
  border-radius: 12rpx;
}
.log-icon { font-size: 28rpx; }
.log-amount { font-size: $font-body; color: $text-primary; flex: 1; }
.log-time { font-size: $font-caption; color: $text-muted; }

.history-card {
  @extend %card-glow;
  margin-bottom: $card-gap;
}
.week-bars {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  height: 240rpx;
  gap: 12rpx;
}
.day-bar {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8rpx;
}
.bar-bg {
  width: 100%;
  height: 160rpx;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 8rpx;
  position: relative;
  overflow: hidden;
}
.bar-fill {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: $gradient-accent;
  border-radius: 8rpx;
  transition: height 0.5s ease;
}
.bar-val { font-size: 18rpx; color: $text-secondary; }
.bar-date { font-size: 18rpx; color: $text-muted; }
</style>

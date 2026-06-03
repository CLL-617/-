<template>
  <view class="trend-card animate-fade-in-up" @click="$emit('click')">
    <view class="trend-header">
      <text class="trend-title">体重趋势</text>
      <text class="trend-period">近7天</text>
    </view>
    <view class="trend-body">
      <view class="trend-stats">
        <view class="trend-stat">
          <text class="stat-value">{{ currentWeight }}</text>
          <text class="stat-unit">kg</text>
          <text class="stat-label">当前</text>
        </view>
        <view class="trend-stat">
          <text class="stat-value" :class="{ down: weightDiff < 0, up: weightDiff > 0 }">{{ weightDiff > 0 ? '+' : '' }}{{ weightDiff }}</text>
          <text class="stat-unit">kg</text>
          <text class="stat-label">变化</text>
        </view>
      </view>
      <view class="trend-chart-wrap">
        <canvas canvas-id="trendCanvas" id="trendCanvas" class="trend-canvas" :style="{ width: chartW + 'px', height: chartH + 'px' }"></canvas>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted, watch, getCurrentInstance } from 'vue'
import { getCheckinHistory } from '@/api/checkin'
import { getToday, formatDate } from '@/utils/date'

const emit = defineEmits(['click'])

const chartW = 280
const chartH = 100
const weights = ref([])
const dates = ref([])
const currentWeight = ref('--')
const weightDiff = ref(0)

onMounted(() => loadData())

async function loadData() {
  try {
    const res = await getCheckinHistory()
    if (res?.data && res.data.length > 0) {
      const records = res.data
        .filter(r => r.weight > 0)
        .sort((a, b) => a.date.localeCompare(b.date))
        .slice(-7)

      weights.value = records.map(r => r.weight)
      dates.value = records.map(r => r.date.slice(5))

      if (records.length > 0) {
        currentWeight.value = records[records.length - 1].weight
        if (records.length >= 2) {
          weightDiff.value = +(records[records.length - 1].weight - records[0].weight).toFixed(1)
        }
      }
      setTimeout(drawChart, 100)
    }
  } catch (e) {
    console.error('加载体重趋势失败:', e)
  }
}

function drawChart() {
  const data = weights.value
  if (data.length < 2) return

  const ctx = wx.createCanvasContext('trendCanvas', getCurrentInstance())
  const w = chartW
  const h = chartH
  const padT = 10
  const padB = 20
  const padL = 5
  const padR = 5
  const chartAreaH = h - padT - padB
  const chartAreaW = w - padL - padR

  const min = Math.min(...data) - 0.5
  const max = Math.max(...data) + 0.5
  const range = max - min || 1

  const points = data.map((v, i) => ({
    x: padL + (i / (data.length - 1)) * chartAreaW,
    y: padT + (1 - (v - min) / range) * chartAreaH
  }))

  // Gradient fill
  const gradient = ctx.createLinearGradient(0, padT, 0, h - padB)
  gradient.addColorStop(0, 'rgba(255, 255, 255, 0.15)')
  gradient.addColorStop(1, 'rgba(255, 255, 255, 0)')

  // Fill area
  ctx.beginPath()
  ctx.moveTo(points[0].x, h - padB)
  points.forEach(p => ctx.lineTo(p.x, p.y))
  ctx.lineTo(points[points.length - 1].x, h - padB)
  ctx.closePath()
  ctx.setFillStyle(gradient)
  ctx.fill()

  // Line
  ctx.beginPath()
  points.forEach((p, i) => {
    if (i === 0) ctx.moveTo(p.x, p.y)
    else ctx.lineTo(p.x, p.y)
  })
  ctx.setStrokeStyle('rgba(255, 255, 255, 0.8)')
  ctx.setLineWidth(2)
  ctx.setLineCap('round')
  ctx.setLineJoin('round')
  ctx.stroke()

  // Data points
  points.forEach(p => {
    ctx.beginPath()
    ctx.arc(p.x, p.y, 3, 0, 2 * Math.PI)
    ctx.setFillStyle('#FFFFFF')
    ctx.fill()
  })

  // Date labels
  const labelStep = Math.max(1, Math.floor(dates.value.length / 4))
  ctx.setFontSize(9)
  ctx.setFillStyle('rgba(255, 255, 255, 0.4)')
  ctx.setTextAlign('center')
  dates.value.forEach((d, i) => {
    if (i % labelStep === 0 || i === dates.value.length - 1) {
      ctx.fillText(d, points[i].x, h - 4)
    }
  })

  ctx.draw()
}
</script>

<style lang="scss" scoped>
.trend-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.trend-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16rpx;
}
.trend-title { font-size: $font-body; font-weight: 600; color: $text-primary; }
.trend-period { font-size: 22rpx; color: $text-muted; }
.trend-body { display: flex; align-items: center; gap: 24rpx; }
.trend-stats { display: flex; flex-direction: column; gap: 20rpx; min-width: 100rpx; }
.trend-stat { display: flex; align-items: baseline; gap: 4rpx; flex-wrap: wrap; }
.stat-value {
  font-size: 36rpx;
  font-weight: 800;
  color: $text-primary;
}
.stat-value.down { color: #4CAF50; }
.stat-value.up { color: #FF7043; }
.stat-unit { font-size: 20rpx; color: $text-muted; }
.stat-label { font-size: 20rpx; color: $text-muted; width: 100%; display: block; }
.trend-chart-wrap { flex: 1; overflow: hidden; }
.trend-canvas { width: 280rpx; height: 100rpx; }
</style>

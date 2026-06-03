<template>
  <view class="ring-card animate-fade-in-up" @click="$emit('click')">
    <view class="ring-wrapper">
      <canvas canvas-id="ringCanvas" id="ringCanvas" class="ring-canvas" :style="{ width: canvasSize + 'px', height: canvasSize + 'px' }"></canvas>
      <view class="ring-center">
        <text class="ring-value">{{ value }}</text>
        <text class="ring-unit">/ {{ target }} kcal</text>
        <text class="ring-label">{{ label }}</text>
      </view>
    </view>
    <view class="ring-footer">
      <view class="ring-stat">
        <text class="ring-stat-value">{{ percentage }}%</text>
        <text class="ring-stat-label">完成度</text>
      </view>
      <view class="ring-divider"></view>
      <view class="ring-stat">
        <text class="ring-stat-value">{{ remaining }}</text>
        <text class="ring-stat-label">剩余 kcal</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { computed, onMounted, watch, getCurrentInstance } from 'vue'

const props = defineProps({
  value: { type: [Number, String], default: 0 },
  target: { type: [Number, String], default: 2000 },
  label: { type: String, default: '' }
})
defineEmits(['click'])

const canvasSize = 240
const percentage = computed(() => {
  const val = Number(props.value)
  const tgt = Number(props.target)
  if (!tgt) return 0
  return Math.min(Math.round((val / tgt) * 100), 100)
})
const remaining = computed(() => {
  const val = Number(props.value)
  const tgt = Number(props.target)
  return Math.max(tgt - val, 0)
})

function drawRing() {
  const ctx = wx.createCanvasContext('ringCanvas', getCurrentInstance())
  const cx = canvasSize / 2
  const cy = canvasSize / 2
  const radius = (canvasSize - 24) / 2
  const lineWidth = 12

  // 背景环
  ctx.beginPath()
  ctx.arc(cx, cy, radius, 0, 2 * Math.PI)
  ctx.setStrokeStyle('rgba(255, 255, 255, 0.06)')
  ctx.setLineWidth(lineWidth)
  ctx.setLineCap('round')
  ctx.stroke()

  // 进度环
  const endAngle = -Math.PI / 2 + (percentage.value / 100) * 2 * Math.PI
  const gradient = ctx.createLinearGradient(0, 0, canvasSize, canvasSize)
  gradient.addColorStop(0, '#FFFFFF')
  gradient.addColorStop(1, 'rgba(255, 255, 255, 0.75)')
  ctx.beginPath()
  ctx.arc(cx, cy, radius, -Math.PI / 2, endAngle)
  ctx.setStrokeStyle(gradient)
  ctx.setLineWidth(lineWidth)
  ctx.setLineCap('round')
  ctx.stroke()

  ctx.draw()
}

onMounted(() => {
  setTimeout(drawRing, 100)
})

watch(() => props.value, () => {
  setTimeout(drawRing, 50)
})
</script>

<style lang="scss" scoped>
.ring-card {
  @extend %card-glow;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 40rpx $card-padding;
  position: relative;
  overflow: hidden;
}
.ring-card::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle at 30% 30%, rgba(255, 255, 255, 0.06) 0%, transparent 50%);
  pointer-events: none;
}

.ring-wrapper {
  position: relative;
  width: 240rpx;
  height: 240rpx;
  margin-bottom: 32rpx;
}
.ring-canvas {
  width: 240rpx;
  height: 240rpx;
}
.ring-center {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
.ring-value {
  font-size: 56rpx;
  font-weight: 800;
  letter-spacing: -2rpx;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.ring-unit {
  font-size: 20rpx;
  color: $text-muted;
  margin-top: 4rpx;
}
.ring-label {
  font-size: $font-caption;
  color: $text-secondary;
  margin-top: 4rpx;
}

.ring-footer {
  display: flex;
  align-items: center;
  gap: 40rpx;
  width: 100%;
  justify-content: center;
}
.ring-divider {
  width: 1rpx;
  height: 48rpx;
  background: rgba(255, 255, 255, 0.08);
}
.ring-stat { text-align: center; }
.ring-stat-value {
  font-size: $font-body;
  font-weight: 700;
  color: $accent;
  display: block;
}
.ring-stat-label {
  font-size: 20rpx;
  color: $text-muted;
  display: block;
  margin-top: 4rpx;
}
</style>

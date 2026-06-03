<template>
  <view class="stat-card" @click="$emit('click')">
    <view class="stat-icon-wrap" :style="{ background: iconBg }">
      <text class="stat-icon">{{ icon }}</text>
    </view>
    <view class="stat-info">
      <text class="stat-value" :style="{ color: color || $accent }">{{ value }}</text>
      <text class="stat-label">{{ label }}</text>
    </view>
    <view class="stat-glow" :style="{ background: glowColor }"></view>
  </view>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  icon: { type: String, default: '' },
  value: { type: [Number, String], default: 0 },
  label: { type: String, default: '' },
  color: { type: String, default: '' }
})
defineEmits(['click'])

const iconBg = computed(() => {
  const c = props.color || '#FFFFFF'
  return c + '15'
})
const glowColor = computed(() => {
  const c = props.color || '#FFFFFF'
  return `radial-gradient(circle, ${c}10 0%, transparent 70%)`
})
</script>

<style lang="scss" scoped>
.stat-card {
  @extend %card-gradient;
  position: relative;
  overflow: hidden;
  transition: all 0.3s ease;
}
.stat-card:active {
  transform: scale(0.97);
}

.stat-icon-wrap {
  width: 72rpx;
  height: 72rpx;
  border-radius: 20rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 20rpx;
}
.stat-icon { font-size: 36rpx; }

.stat-info { position: relative; z-index: 1; }
.stat-value {
  font-size: 48rpx;
  font-weight: 800;
  letter-spacing: -2rpx;
  display: block;
}
.stat-label {
  font-size: $font-caption;
  color: $text-secondary;
  display: block;
  margin-top: 4rpx;
}

.stat-glow {
  position: absolute;
  bottom: -30rpx;
  right: -30rpx;
  width: 160rpx;
  height: 160rpx;
  border-radius: 50%;
  pointer-events: none;
}
</style>

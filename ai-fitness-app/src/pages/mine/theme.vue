<template>
  <view class="theme-page" :style="themeStore.pageStyle">
    <view class="theme-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">主题设置</text>
      </view>
    </view>

    <!-- Preset Themes -->
    <view class="preset-section animate-fade-in-up delay-1">
      <text class="section-title">预设主题</text>
      <view class="preset-grid">
        <view
          class="preset-card"
          :class="{ active: themeStore.currentId === id }"
          v-for="(t, id) in themeStore.presets"
          :key="id"
          @click="selectTheme(id)"
        >
          <view class="preset-preview" :style="{ background: t.bg }">
            <view class="preview-accent" :style="{ background: t.gradientAccent }"></view>
            <view class="preview-card" :style="{ background: t.cardBg, borderColor: t.cardBorder }"></view>
            <view class="preview-card small" :style="{ background: t.cardBg, borderColor: t.cardBorder }"></view>
          </view>
          <text class="preset-name">{{ t.name }}</text>
          <view class="preset-check" v-if="themeStore.currentId === id">
            <text class="check-icon">✓</text>
          </view>
        </view>
      </view>
    </view>

    <!-- Custom Background -->
    <view class="custom-section animate-fade-in-up delay-2">
      <text class="section-title">自定义背景</text>
      <view class="custom-card">
        <view class="custom-preview" :style="customBgStyle">
          <text class="custom-hint" v-if="!themeStore.customBg">点击下方设置背景图</text>
          <image v-else :src="themeStore.customBg" mode="aspectFill" class="custom-bg-img" />
        </view>
        <view class="custom-btns">
          <view class="custom-btn" @click="chooseBg">
            <text class="custom-btn-icon">🖼️</text>
            <text class="custom-btn-text">选择图片</text>
          </view>
          <view class="custom-btn" @click="resetBg" v-if="themeStore.customBg">
            <text class="custom-btn-icon">↩️</text>
            <text class="custom-btn-text">恢复默认</text>
          </view>
        </view>
      </view>
    </view>

    <!-- Preview -->
    <view class="preview-section animate-fade-in-up delay-3">
      <text class="section-title">效果预览</text>
      <view class="preview-cards" :style="{ background: current.bg, borderRadius: '24rpx', padding: '24rpx' }">
        <!-- Simulated header -->
        <view class="sim-header">
          <text class="sim-title" :style="{ color: current.textPrimary }">页面标题</text>
          <view class="sim-badge" :style="{ background: current.gradientAccent }">
            <text class="sim-badge-text" :style="{ color: current.bg }">按钮</text>
          </view>
        </view>

        <!-- Simulated cards -->
        <view class="sim-card" :style="{ background: current.gradientCard, borderColor: current.cardBorder }">
          <text class="sim-card-title" :style="{ color: current.textPrimary }">卡片标题</text>
          <text class="sim-card-body" :style="{ color: current.textSecondary }">这是一段描述文字</text>
          <view class="sim-progress-track" :style="{ background: current.cardBg }">
            <view class="sim-progress-fill" :style="{ background: current.gradientAccent }"></view>
          </view>
        </view>

        <view class="sim-card" :style="{ background: current.gradientCard, borderColor: current.cardBorder }">
          <view class="sim-row">
            <text class="sim-num" :style="{ color: current.accent }">128</text>
            <text class="sim-label" :style="{ color: current.textMuted }">数值单位</text>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { computed } from 'vue'
import { useThemeStore } from '@/store/theme'

const themeStore = useThemeStore()

const current = computed(() => themeStore.current)

const customBgStyle = computed(() => {
  if (themeStore.customBg) {
    return { backgroundImage: `url(${themeStore.customBg})`, backgroundSize: 'cover', backgroundPosition: 'center' }
  }
  return { background: current.value.bg }
})

function selectTheme(id) {
  themeStore.setTheme(id)
  uni.showToast({ title: '已切换', icon: 'success' })
}

function chooseBg() {
  uni.chooseImage({
    count: 1,
    sourceType: ['album'],
    sizeType: ['compressed'],
    success: (res) => {
      themeStore.setCustomBg(res.tempFilePaths[0])
      uni.showToast({ title: '背景已设置', icon: 'success' })
    }
  })
}

function resetBg() {
  themeStore.setCustomBg('')
  uni.showToast({ title: '已恢复', icon: 'success' })
}

function goBack() { uni.navigateBack() }
</script>

<style lang="scss" scoped>
.theme-page { @extend %page-container; }
.theme-header { margin-bottom: 24rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.section-title {
  font-size: $font-body;
  font-weight: 600;
  color: $text-primary;
  display: block;
  margin-bottom: 20rpx;
}

.preset-section { margin-bottom: 32rpx; }
.preset-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16rpx;
}
.preset-card {
  position: relative;
  border-radius: 20rpx;
  overflow: hidden;
  border: 2rpx solid rgba(255, 255, 255, 0.06);
  transition: all 0.3s ease;
}
.preset-card.active {
  border-color: rgba(255, 255, 255, 0.3);
  box-shadow: 0 0 20rpx rgba(255, 255, 255, 0.1);
}
.preset-card:active { transform: scale(0.96); }
.preset-preview {
  height: 160rpx;
  padding: 16rpx;
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}
.preview-accent {
  height: 16rpx;
  border-radius: 8rpx;
  width: 60%;
}
.preview-card {
  height: 24rpx;
  border-radius: 6rpx;
  border: 1rpx solid;
}
.preview-card.small {
  width: 70%;
  height: 18rpx;
}
.preset-name {
  font-size: 22rpx;
  color: $text-primary;
  text-align: center;
  padding: 12rpx 0;
  background: rgba(255, 255, 255, 0.04);
}
.preset-check {
  position: absolute;
  top: 8rpx;
  right: 8rpx;
  width: 36rpx;
  height: 36rpx;
  border-radius: 50%;
  background: $gradient-accent;
  display: flex;
  align-items: center;
  justify-content: center;
}
.check-icon { font-size: 20rpx; color: $bg-primary; font-weight: 700; }

.custom-section { margin-bottom: 32rpx; }
.custom-card {
  @extend %card-gradient;
}
.custom-preview {
  height: 240rpx;
  border-radius: 16rpx;
  overflow: hidden;
  margin-bottom: 20rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1rpx solid rgba(255, 255, 255, 0.06);
}
.custom-bg-img { width: 100%; height: 100%; }
.custom-hint { font-size: $font-caption; color: $text-muted; }
.custom-btns { display: flex; gap: 16rpx; }
.custom-btn {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12rpx;
  padding: 24rpx 0;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 16rpx;
  transition: all 0.3s ease;
}
.custom-btn:active { background: rgba(255, 255, 255, 0.1); transform: scale(0.97); }
.custom-btn-icon { font-size: 32rpx; }
.custom-btn-text { font-size: $font-body; color: $text-primary; }

.preview-section { margin-bottom: 32rpx; }
.preview-cards {
  border: 1rpx solid rgba(255, 255, 255, 0.06);
}
.sim-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20rpx; }
.sim-title { font-size: 32rpx; font-weight: 700; }
.sim-badge {
  padding: 10rpx 28rpx;
  border-radius: 24rpx;
}
.sim-badge-text { font-size: 24rpx; font-weight: 700; }
.sim-card {
  border-radius: 16rpx;
  padding: 20rpx;
  margin-bottom: 16rpx;
  border: 1rpx solid;
}
.sim-card-title { font-size: 28rpx; font-weight: 600; display: block; margin-bottom: 8rpx; }
.sim-card-body { font-size: 24rpx; display: block; margin-bottom: 16rpx; }
.sim-progress-track { height: 12rpx; border-radius: 6rpx; overflow: hidden; }
.sim-progress-fill { height: 100%; width: 65%; border-radius: 6rpx; }
.sim-row { display: flex; align-items: baseline; gap: 8rpx; }
.sim-num { font-size: 48rpx; font-weight: 800; }
.sim-label { font-size: 24rpx; }
</style>

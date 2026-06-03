<template>
  <view class="training-page" :style="themeStore.pageStyle">
    <!-- 状态栏占位 -->
    <view :style="{ height: statusBarHeight + 'px' }"></view>

    <view class="page-header animate-fade-in-up">
      <view class="header-left">
        <text class="page-title">训练计划</text>
        <text class="page-subtitle">选择今天的目标</text>
      </view>
      <view class="header-right">
        <view class="icon-btn" @click="handleSeed">
          <text class="icon-btn-text">🔄</text>
        </view>
        <view class="icon-btn" @click="goStats">
          <text class="icon-btn-text">📊</text>
        </view>
      </view>
    </view>

    <!-- AI 教练入口 -->
    <view class="ai-entry animate-fade-in-up delay-1" @click="goAI">
      <view class="ai-entry-left">
        <text class="ai-entry-icon">🤖</text>
        <view class="ai-entry-info">
          <text class="ai-entry-title">AI 智能教练</text>
          <text class="ai-entry-desc">个性化训练建议 · 数据分析</text>
        </view>
      </view>
      <text class="ai-entry-arrow">→</text>
    </view>

    <!-- 分类标签 -->
    <scroll-view scroll-x class="tab-scroll animate-fade-in-up delay-1" :show-scrollbar="false">
      <view
        v-for="c in categories"
        :key="c.value"
        class="tab-item"
        :class="{ active: currentCategory === c.value }"
        @click="switchCategory(c.value)"
      >
        <text class="tab-icon">{{ c.icon }}</text>
        <text class="tab-text">{{ c.label }}</text>
      </view>
    </scroll-view>

    <!-- 训练计划列表 -->
    <view class="plan-list">
      <view
        class="plan-card animate-fade-in-up"
        v-for="(p, i) in trainingStore.plans"
        :key="p._id"
        @click="goDetail(p._id)"
        :style="{ animationDelay: (i * 0.08 + 0.2) + 's' }"
      >
        <view class="plan-glow"></view>
        <view class="plan-content">
          <view class="plan-top">
            <view class="plan-name-row">
              <text class="plan-name">{{ p.name }}</text>
              <view class="plan-tag" :class="p.difficulty">
                <text class="plan-tag-text">{{ difficultyMap[p.difficulty] }}</text>
              </view>
            </view>
          </view>
          <view class="plan-meta">
            <view class="meta-chip">
              <text class="meta-icon">⏱</text>
              <text class="meta-text">{{ p.duration }}分钟</text>
            </view>
            <view class="meta-chip">
              <text class="meta-icon">💪</text>
              <text class="meta-text">{{ p.exercises.length }}个动作</text>
            </view>
          </view>
          <view class="plan-progress">
            <view class="progress-track">
              <view class="progress-fill" :style="{ width: (Math.random() * 60 + 20) + '%' }"></view>
            </view>
          </view>
        </view>
      </view>
    </view>

    <!-- 空状态 -->
    <view class="empty-state" v-if="trainingStore.plans.length === 0">
      <text class="empty-icon">🏋️</text>
      <text class="empty-text">暂无训练计划</text>
      <text class="empty-hint">点击右上角导入训练计划</text>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useTrainingStore } from '@/store/training'
import { seedTrainingPlans } from '@/api/training'
import { useThemeStore } from '@/store/theme'

const trainingStore = useTrainingStore()
const themeStore = useThemeStore()
const statusBarHeight = ref(20)

const categories = [
  { value: 'all', label: '全部', icon: '🔥' },
  { value: 'chest', label: '胸部', icon: '💪' },
  { value: 'back', label: '背部', icon: '🔙' },
  { value: 'leg', label: '腿部', icon: '🦵' },
  { value: 'shoulder', label: '肩部', icon: '🤷' },
  { value: 'hiit', label: 'HIIT', icon: '⚡' }
]
const currentCategory = ref('all')
const difficultyMap = { easy: '入门', medium: '进阶', hard: '挑战' }

onMounted(() => {
  trainingStore.fetchPlans()
  const sysInfo = uni.getSystemInfoSync()
  statusBarHeight.value = sysInfo.statusBarHeight || 20
})

function switchCategory(cat) {
  currentCategory.value = cat
  trainingStore.fetchPlans(cat)
}

async function handleSeed() {
  uni.showModal({
    title: '初始化训练计划',
    content: '将导入 7 套训练计划（含动作图片），已有数据不受影响。确定继续？',
    success: async (res) => {
      if (!res.confirm) return
      uni.showLoading({ title: '导入中...' })
      const result = await seedTrainingPlans()
      uni.hideLoading()
      if (result?.data?.count) {
        uni.showToast({ title: `已导入 ${result.data.count} 套计划`, icon: 'success' })
        trainingStore.fetchPlans(currentCategory.value)
      }
    }
  })
}

function goDetail(id) {
  uni.navigateTo({ url: `/pages/training/detail?id=${id}` })
}
function goStats() {
  uni.navigateTo({ url: '/pages/training/stats' })
}
function goAI() {
  uni.navigateTo({ url: '/pages/ai/index' })
}
</script>

<style lang="scss" scoped>
.training-page {
  @extend %page-container;
  padding-bottom: calc(env(safe-area-inset-bottom) + 180rpx);
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  padding: 32rpx 0 16rpx;
}
.page-title {
  font-size: 48rpx;
  font-weight: 800;
  color: $text-primary;
  display: block;
  letter-spacing: 2rpx;
}
.page-subtitle {
  font-size: $font-caption;
  color: $text-secondary;
  display: block;
  margin-top: 8rpx;
}
.header-right { display: flex; gap: 16rpx; }
.icon-btn {
  width: 72rpx;
  height: 72rpx;
  border-radius: 20rpx;
  background: rgba(255, 255, 255, 0.06);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
}
.icon-btn:active {
  background: rgba(124, 77, 255, 0.15);
  border-color: rgba(124, 77, 255, 0.3);
  transform: scale(0.92);
}
.icon-btn-text { font-size: 32rpx; }

/* AI 教练入口 */
.ai-entry {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 28rpx 32rpx;
  margin-bottom: 24rpx;
  background: linear-gradient(135deg, rgba(124, 77, 255, 0.15), rgba(124, 77, 255, 0.05));
  border: 1rpx solid rgba(124, 77, 255, 0.25);
  border-radius: 24rpx;
  transition: all 0.3s;
}
.ai-entry:active { transform: scale(0.98); background: linear-gradient(135deg, rgba(124, 77, 255, 0.25), rgba(124, 77, 255, 0.1)); }
.ai-entry-left { display: flex; align-items: center; gap: 20rpx; }
.ai-entry-icon { font-size: 48rpx; }
.ai-entry-info { display: flex; flex-direction: column; }
.ai-entry-title { font-size: $font-body; font-weight: 700; color: $text-primary; }
.ai-entry-desc { font-size: 22rpx; color: $text-secondary; margin-top: 4rpx; }
.ai-entry-arrow { font-size: 32rpx; color: #7C4DFF; font-weight: 700; }

/* 分类标签 */
.tab-scroll {
  white-space: nowrap;
  margin-bottom: 28rpx;
}
.tab-item {
  display: inline-flex;
  align-items: center;
  gap: 8rpx;
  padding: 16rpx 32rpx;
  margin-right: 16rpx;
  border-radius: 32rpx;
  background: rgba(255, 255, 255, 0.04);
  backdrop-filter: blur(10px);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  transition: all 0.3s ease;
}
.tab-item:active { transform: scale(0.95); }
.tab-item.active {
  background: linear-gradient(135deg, rgba(124, 77, 255, 0.25), rgba(124, 77, 255, 0.1));
  border-color: rgba(124, 77, 255, 0.4);
  box-shadow: 0 0 24rpx rgba(124, 77, 255, 0.2);
}
.tab-icon { font-size: 28rpx; }
.tab-text {
  font-size: $font-body;
  color: $text-secondary;
  font-weight: 500;
}
.tab-item.active .tab-text {
  color: #7C4DFF;
  font-weight: 600;
}

/* 训练计划卡片 */
.plan-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}
.plan-card {
  position: relative;
  background: linear-gradient(145deg, rgba(255, 255, 255, 0.06), rgba(255, 255, 255, 0.02));
  backdrop-filter: blur(24px);
  border-radius: 28rpx;
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  overflow: hidden;
  transition: all 0.3s ease;
}
.plan-card:active { transform: scale(0.98); }
.plan-glow {
  position: absolute;
  top: -30rpx;
  right: -30rpx;
  width: 160rpx;
  height: 160rpx;
  background: radial-gradient(circle, rgba(124, 77, 255, 0.15) 0%, transparent 70%);
  pointer-events: none;
}
.plan-content { padding: 32rpx; position: relative; z-index: 1; }
.plan-top { margin-bottom: 20rpx; }
.plan-name-row { display: flex; justify-content: space-between; align-items: center; }
.plan-name {
  font-size: 32rpx;
  font-weight: 700;
  color: $text-primary;
}
.plan-tag {
  padding: 6rpx 20rpx;
  border-radius: 12rpx;
  background: rgba(124, 77, 255, 0.12);
}
.plan-tag-text {
  font-size: 22rpx;
  color: #7C4DFF;
  font-weight: 600;
}
.plan-tag.hard {
  background: rgba(255, 112, 67, 0.12);
}
.plan-tag.hard .plan-tag-text {
  color: #FF7043;
}
.plan-meta {
  display: flex;
  gap: 16rpx;
  margin-bottom: 20rpx;
}
.meta-chip {
  display: flex;
  align-items: center;
  gap: 8rpx;
  padding: 8rpx 16rpx;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 12rpx;
}
.meta-icon { font-size: 24rpx; }
.meta-text { font-size: $font-caption; color: $text-secondary; }
.plan-progress { margin-top: 8rpx; }
.progress-track {
  height: 6rpx;
  background: rgba(255, 255, 255, 0.06);
  border-radius: 3rpx;
  overflow: hidden;
}
.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #7C4DFF, #6C63FF);
  border-radius: 3rpx;
  box-shadow: 0 0 12rpx rgba(124, 77, 255, 0.4);
  transition: width 0.5s ease;
}

/* 空状态 */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 80rpx 0;
}
.empty-icon { font-size: 80rpx; margin-bottom: 24rpx; }
.empty-text { font-size: $font-body; color: $text-secondary; margin-bottom: 12rpx; }
.empty-hint { font-size: $font-caption; color: $text-muted; }
</style>

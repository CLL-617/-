<template>
  <view class="ai-page" :style="themeStore.pageStyle">
    <view class="ai-header animate-fade-in-up">
      <text class="back-btn" @click="goBack">←</text>
      <text class="page-title">AI 教练</text>
    </view>

    <!-- AI 教练形象 -->
    <view class="coach-card animate-fade-in-up delay-1">
      <view class="coach-avatar-wrap">
        <text class="coach-avatar">🤖</text>
        <view class="coach-glow"></view>
      </view>
      <text class="coach-name">智能健身教练</text>
      <text class="coach-desc">基于你的数据，提供个性化建议</text>
    </view>

    <!-- 功能入口 -->
    <view class="feature-grid animate-fade-in-up delay-2">
      <view class="feature-card" @click="goChat">
        <view class="feature-icon-wrap chat-bg">
          <text class="feature-icon">💬</text>
        </view>
        <text class="feature-title">AI 对话</text>
        <text class="feature-desc">随时提问健身问题</text>
      </view>

      <view class="feature-card" @click="goReport">
        <view class="feature-icon-wrap report-bg">
          <text class="feature-icon">📊</text>
        </view>
        <text class="feature-title">数据报告</text>
        <text class="feature-desc">分析你的健身数据</text>
      </view>

      <view class="feature-card" @click="goDietAdvice">
        <view class="feature-icon-wrap diet-bg">
          <text class="feature-icon">🥗</text>
        </view>
        <text class="feature-title">饮食建议</text>
        <text class="feature-desc">个性化营养方案</text>
      </view>

      <view class="feature-card" @click="goTrainingPlan">
        <view class="feature-icon-wrap plan-bg">
          <text class="feature-icon">📋</text>
        </view>
        <text class="feature-title">训练计划</text>
        <text class="feature-desc">智能生成周计划</text>
      </view>
    </view>

    <!-- 快速提问 -->
    <view class="quick-section animate-fade-in-up delay-3">
      <text class="section-title">快速提问</text>
      <view class="quick-list">
        <view class="quick-item" v-for="q in quickQuestions" :key="q" @click="askQuestion(q)">
          <text class="quick-text">{{ q }}</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { useThemeStore } from '@/store/theme'

const themeStore = useThemeStore()

const quickQuestions = [
  '如何减脂不减肌？',
  '增肌期怎么吃？',
  '深蹲膝盖疼怎么办？',
  '一周练几次最好？',
  '蛋白质要吃多少？'
]

function goBack() { uni.navigateBack() }
function goChat() { uni.navigateTo({ url: '/pages/ai/chat' }) }
function goReport() { uni.navigateTo({ url: '/pages/ai/report' }) }
function goDietAdvice() { uni.navigateTo({ url: '/pages/ai/diet-advice' }) }
function goTrainingPlan() { uni.navigateTo({ url: '/pages/ai/training-plan' }) }

function askQuestion(q) {
  uni.navigateTo({ url: `/pages/ai/chat?question=${encodeURIComponent(q)}` })
}
</script>

<style lang="scss" scoped>
.ai-page { @extend %page-container; padding-bottom: 48rpx; }

.ai-header {
  display: flex;
  align-items: center;
  gap: 16rpx;
  margin-bottom: 32rpx;
}
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.back-btn:active { opacity: 0.6; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

/* 教练卡片 */
.coach-card {
  @extend %card-glow;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 48rpx 32rpx;
  margin-bottom: 28rpx;
  position: relative;
  overflow: hidden;
}
.coach-card::after {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle at 50% 30%, rgba(124, 77, 255, 0.06) 0%, transparent 50%);
  pointer-events: none;
}
.coach-avatar-wrap { position: relative; margin-bottom: 20rpx; }
.coach-avatar { font-size: 100rpx; position: relative; z-index: 1; }
.coach-glow {
  position: absolute;
  top: -30rpx;
  left: -30rpx;
  right: -30rpx;
  bottom: -30rpx;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(124, 77, 255, 0.2) 0%, transparent 70%);
  animation: pulse 3s infinite;
}
.coach-name { font-size: 36rpx; font-weight: 700; color: $text-primary; }
.coach-desc { font-size: $font-caption; color: $text-secondary; margin-top: 8rpx; }

/* 功能网格 */
.feature-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20rpx;
  margin-bottom: 32rpx;
}
.feature-card {
  @extend %card-gradient;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 32rpx 20rpx;
  gap: 12rpx;
  transition: all 0.3s ease;
}
.feature-card:active { transform: scale(0.96); }
.feature-icon-wrap {
  width: 80rpx;
  height: 80rpx;
  border-radius: 24rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}
.chat-bg { background: rgba(66, 165, 245, 0.15); }
.report-bg { background: rgba(124, 77, 255, 0.15); }
.diet-bg { background: rgba(102, 187, 106, 0.15); }
.plan-bg { background: rgba(255, 167, 38, 0.15); }
.feature-icon { font-size: 40rpx; }
.feature-title { font-size: $font-body; font-weight: 600; color: $text-primary; }
.feature-desc { font-size: 22rpx; color: $text-secondary; text-align: center; }

/* 快速提问 */
.quick-section { margin-bottom: 32rpx; }
.section-title { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; margin-bottom: 20rpx; }
.quick-list { display: flex; flex-direction: column; gap: 12rpx; }
.quick-item {
  padding: 24rpx 28rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 20rpx;
  transition: all 0.3s ease;
}
.quick-item:active { background: rgba(124, 77, 255, 0.1); transform: scale(0.98); }
.quick-text { font-size: $font-body; color: $text-secondary; }
</style>

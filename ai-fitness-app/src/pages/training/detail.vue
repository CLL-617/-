<template>
  <view class="detail-page" v-if="plan" :style="themeStore.pageStyle">
    <view class="detail-header animate-fade-in-up">
      <text class="detail-name">{{ plan.name }}</text>
      <view class="detail-meta">
        <view class="meta-badge">
          <text>⏱ {{ plan.duration }}分钟</text>
        </view>
        <view class="meta-badge">
          <text>💪 {{ plan.exercises.length }}个动作</text>
        </view>
      </view>
    </view>

    <view class="exercise-list">
      <ExerciseItem
        v-for="(ex, i) in plan.exercises"
        :key="i"
        :name="ex.name"
        :description="ex.description"
        :gifUrl="ex.gifUrl"
        :videoUrl="ex.videoUrl"
        :sets="ex.sets"
        :reps="ex.reps"
        :restSeconds="ex.restSeconds"
      />
    </view>

    <view class="bottom-bar">
      <button class="start-btn" @click="handleStart">开始训练</button>
    </view>
  </view>
</template>

<script setup>
import { computed } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import { useTrainingStore } from '@/store/training'
import ExerciseItem from '@/components/ExerciseItem.vue'
import { useThemeStore } from '@/store/theme'

const trainingStore = useTrainingStore()
const themeStore = useThemeStore()
const plan = computed(() => trainingStore.currentPlan)

onLoad((options) => {
  if (options.id) trainingStore.fetchPlanDetail(options.id)
})

function handleStart() {
  uni.navigateTo({ url: `/pages/training/workout?id=${plan.value._id}` })
}
</script>

<style lang="scss" scoped>
.detail-page { @extend %page-container; padding-bottom: 160rpx; }
.detail-header { margin-bottom: 32rpx; }
.detail-name {
  font-size: 48rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.detail-meta { display: flex; gap: 16rpx; margin-top: 16rpx; }
.meta-badge {
  font-size: $font-caption;
  color: $text-secondary;
  background: rgba(255, 255, 255, 0.06);
  padding: 8rpx 24rpx;
  border-radius: 20rpx;
  border: 1rpx solid rgba(255, 255, 255, 0.04);
}
.exercise-list { display: flex; flex-direction: column; }
.bottom-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 24rpx 32rpx;
  background: linear-gradient(to top, $bg-primary 60%, transparent);
  backdrop-filter: blur(20px);
}
.start-btn {
  width: 100%;
  height: 96rpx;
  background: $gradient-accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 48rpx;
  box-shadow: 0 8rpx 32rpx rgba(255, 255, 255, 0.3);
  transition: all 0.3s ease;
}
.start-btn:active { transform: scale(0.97); box-shadow: 0 4rpx 16rpx rgba(255, 255, 255, 0.2); }
</style>

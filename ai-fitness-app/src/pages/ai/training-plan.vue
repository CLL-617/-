<template>
  <view class="plan-page" :style="themeStore.pageStyle">
    <view class="page-header">
      <text class="back-btn" @click="goBack">←</text>
      <text class="page-title">智能训练计划</text>
    </view>

    <!-- 加载中 -->
    <view class="loading-wrap" v-if="loading">
      <text class="loading-icon">📋</text>
      <text class="loading-text">AI 正在生成训练计划...</text>
    </view>

    <template v-else>
      <!-- 计划概览 -->
      <view class="overview-card animate-fade-in-up">
        <text class="overview-title">{{ plan.name }}</text>
        <text class="overview-desc">{{ plan.description }}</text>
        <view class="overview-tags">
          <view class="tag" v-for="t in plan.tags" :key="t">
            <text class="tag-text">{{ t }}</text>
          </view>
        </view>
      </view>

      <!-- 每日计划 -->
      <view class="day-card animate-fade-in-up" v-for="(day, i) in plan.days" :key="i" :style="{ animationDelay: (i * 0.1 + 0.2) + 's' }">
        <view class="day-header">
          <text class="day-name">{{ day.name }}</text>
          <text class="day-focus">{{ day.focus }}</text>
        </view>
        <view class="exercise-list">
          <view class="exercise-item" v-for="(ex, j) in day.exercises" :key="j">
            <view class="ex-num">{{ j + 1 }}</view>
            <view class="ex-info">
              <text class="ex-name">{{ ex.name }}</text>
              <text class="ex-detail">{{ ex.sets }}组 × {{ ex.reps }}次</text>
            </view>
            <text class="ex-rest">休息 {{ ex.rest }}s</text>
          </view>
        </view>
      </view>

      <view class="regen-btn animate-fade-in-up delay-3" @click="generatePlan">
        <text class="regen-text">重新生成计划</text>
      </view>
    </template>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useThemeStore } from '@/store/theme'
import { useUserStore } from '@/store/user'
import { getAITrainingPlan } from '@/api/ai'

const themeStore = useThemeStore()
const userStore = useUserStore()
const loading = ref(true)
const plan = ref({ name: '', description: '', tags: [], days: [] })

onMounted(async () => {
  await userStore.fetchProfile()
  generatePlan()
})

async function generatePlan() {
  loading.value = true
  try {
    const u = userStore.userInfo
    const res = await getAITrainingPlan({
      weight: u?.currentWeight,
      targetWeight: u?.targetWeight,
      height: u?.height,
      age: u?.age,
      level: u?.fitnessLevel || 'beginner',
      goal: u?.goal || 'lose_fat'
    })

    if (res?.data?.plan) {
      plan.value = res.data.plan
    } else {
      plan.value = defaultPlan()
    }
  } catch (e) {
    plan.value = defaultPlan()
  } finally {
    loading.value = false
  }
}

function defaultPlan() {
  return {
    name: '减脂塑形周计划',
    description: '适合初中级训练者，以复合动作为主，兼顾力量与有氧',
    tags: ['减脂', '塑形', '每周4天', '每次45-60分钟'],
    days: [
      {
        name: '周一 · 胸 + 三头',
        focus: '胸部发力为主',
        exercises: [
          { name: '杠铃卧推', sets: 4, reps: 10, rest: 90 },
          { name: '哑铃飞鸟', sets: 3, reps: 12, rest: 60 },
          { name: '俯卧撑', sets: 3, reps: 15, rest: 60 },
          { name: '绳索下压', sets: 3, reps: 12, rest: 60 }
        ]
      },
      {
        name: '周二 · 背 + 二头',
        focus: '背部宽度与厚度',
        exercises: [
          { name: '引体向上', sets: 4, reps: 8, rest: 90 },
          { name: '杠铃划船', sets: 4, reps: 10, rest: 90 },
          { name: '坐姿下拉', sets: 3, reps: 12, rest: 60 },
          { name: '哑铃弯举', sets: 3, reps: 12, rest: 60 }
        ]
      },
      {
        name: '周四 · 腿 + 核心',
        focus: '下肢力量与稳定性',
        exercises: [
          { name: '深蹲', sets: 4, reps: 10, rest: 120 },
          { name: '罗马尼亚硬拉', sets: 4, reps: 10, rest: 90 },
          { name: '腿举', sets: 3, reps: 12, rest: 90 },
          { name: '平板支撑', sets: 3, reps: 60, rest: 60 }
        ]
      },
      {
        name: '周六 · 肩 + 有氧',
        focus: '肩部塑形 + 燃脂',
        exercises: [
          { name: '哑铃推举', sets: 4, reps: 10, rest: 90 },
          { name: '侧平举', sets: 3, reps: 15, rest: 60 },
          { name: '面拉', sets: 3, reps: 15, rest: 60 },
          { name: 'HIIT 20分钟', sets: 1, reps: 1, rest: 0 }
        ]
      }
    ]
  }
}

function goBack() { uni.navigateBack() }
</script>

<style lang="scss" scoped>
.plan-page { @extend %page-container; padding-bottom: 48rpx; }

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

.overview-card {
  @extend %card-glow;
  margin-bottom: 24rpx;
}
.overview-title { font-size: 36rpx; font-weight: 700; color: $text-primary; display: block; margin-bottom: 12rpx; }
.overview-desc { font-size: $font-body; color: $text-secondary; display: block; margin-bottom: 20rpx; line-height: 1.6; }
.overview-tags { display: flex; flex-wrap: wrap; gap: 12rpx; }
.tag {
  padding: 8rpx 20rpx;
  background: rgba(124, 77, 255, 0.12);
  border-radius: 16rpx;
}
.tag-text { font-size: 22rpx; color: #7C4DFF; }

.day-card {
  @extend %card-gradient;
  margin-bottom: 20rpx;
}
.day-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}
.day-name { font-size: $font-body; font-weight: 700; color: $text-primary; }
.day-focus { font-size: $font-caption; color: $text-secondary; }
.exercise-list { display: flex; flex-direction: column; gap: 16rpx; }
.exercise-item {
  display: flex;
  align-items: center;
  gap: 16rpx;
  padding: 16rpx;
  background: rgba(255, 255, 255, 0.03);
  border-radius: 16rpx;
}
.ex-num {
  width: 44rpx;
  height: 44rpx;
  border-radius: 12rpx;
  background: rgba(124, 77, 255, 0.15);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24rpx;
  font-weight: 700;
  color: #7C4DFF;
  flex-shrink: 0;
}
.ex-info { flex: 1; }
.ex-name { font-size: $font-body; color: $text-primary; display: block; }
.ex-detail { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 4rpx; }
.ex-rest { font-size: 22rpx; color: $text-muted; flex-shrink: 0; }

.regen-btn {
  margin-top: 16rpx;
  padding: 28rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 24rpx;
  text-align: center;
}
.regen-btn:active { background: rgba(124, 77, 255, 0.1); }
.regen-text { font-size: $font-body; color: $text-secondary; }
</style>

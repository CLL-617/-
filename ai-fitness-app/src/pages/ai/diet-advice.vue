<template>
  <view class="diet-page" :style="themeStore.pageStyle">
    <view class="page-header">
      <text class="back-btn" @click="goBack">←</text>
      <text class="page-title">AI 饮食建议</text>
    </view>

    <!-- 当前目标 -->
    <view class="target-card animate-fade-in-up">
      <view class="target-row">
        <view class="target-item">
          <text class="target-value">{{ userInfo.targetWeight || '--' }}kg</text>
          <text class="target-label">目标体重</text>
        </view>
        <view class="target-item">
          <text class="target-value">{{ calcTargetCal }}kcal</text>
          <text class="target-label">建议摄入</text>
        </view>
      </view>
    </view>

    <!-- 加载中 -->
    <view class="loading-wrap" v-if="loading">
      <text class="loading-text">AI 正在生成饮食建议...</text>
    </view>

    <!-- 饮食建议 -->
    <template v-else>
      <view class="meal-card animate-fade-in-up delay-1" v-for="meal in meals" :key="meal.name">
        <view class="meal-header">
          <text class="meal-icon">{{ meal.icon }}</text>
          <text class="meal-name">{{ meal.name }}</text>
          <text class="meal-cal">{{ meal.calories }}kcal</text>
        </view>
        <view class="food-list">
          <view class="food-item" v-for="food in meal.foods" :key="food">
            <text class="food-text">{{ food }}</text>
          </view>
        </view>
      </view>

      <!-- 营养提示 -->
      <view class="tips-card animate-fade-in-up delay-2">
        <text class="tips-title">营养提示</text>
        <view class="tip-item" v-for="(tip, i) in tips" :key="i">
          <text class="tip-icon">{{ tip.icon }}</text>
          <text class="tip-text">{{ tip.text }}</text>
        </view>
      </view>

      <view class="refresh-btn animate-fade-in-up delay-3" @click="generateAdvice">
        <text class="refresh-text">重新生成建议</text>
      </view>
    </template>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useThemeStore } from '@/store/theme'
import { useUserStore } from '@/store/user'
import { useDietStore } from '@/store/diet'
import { getAIDietAdvice } from '@/api/ai'
import { calcBMR, calcTargetCalories } from '@/utils/calc'

const themeStore = useThemeStore()
const userStore = useUserStore()
const dietStore = useDietStore()
const loading = ref(true)

const userInfo = computed(() => userStore.userInfo || {})
const calcTargetCal = computed(() => {
  const u = userInfo.value
  if (!u?.height || !u?.currentWeight || !u?.age) return 2000
  const gender = u.gender === 'female' ? 0 : 1
  const bmr = calcBMR(u.currentWeight, u.height, u.age, gender)
  return calcTargetCalories(bmr, u.activityLevel || 1.3)
})

const meals = ref([])
const tips = ref([])

onMounted(async () => {
  await userStore.fetchProfile()
  await dietStore.fetchRecords()
  generateAdvice()
})

async function generateAdvice() {
  loading.value = true
  try {
    const u = userInfo.value
    const res = await getAIDietAdvice({
      type: 'diet',
      targetCalories: calcTargetCal.value,
      currentWeight: u?.currentWeight,
      targetWeight: u?.targetWeight,
      preferences: u?.dietPreferences || []
    })

    if (res?.data?.meals) {
      meals.value = res.data.meals
      tips.value = res.data.tips || defaultTips()
    } else {
      meals.value = defaultMeals()
      tips.value = defaultTips()
    }
  } catch (e) {
    meals.value = defaultMeals()
    tips.value = defaultTips()
  } finally {
    loading.value = false
  }
}

function defaultMeals() {
  return [
    { name: '早餐', icon: '🌅', calories: 400, foods: ['全麦面包 2片', '鸡蛋 2个', '牛奶 250ml', '香蕉 1根'] },
    { name: '午餐', icon: '☀️', calories: 600, foods: ['糙米饭 150g', '鸡胸肉 150g', '西兰花 100g', '橄榄油少量'] },
    { name: '晚餐', icon: '🌙', calories: 500, foods: ['红薯 200g', '三文鱼 120g', '蔬菜沙拉', '酸奶 100g'] },
    { name: '加餐', icon: '🍎', calories: 200, foods: ['坚果 30g', '蛋白粉 1勺', '苹果 1个'] }
  ]
}

function defaultTips() {
  return [
    { icon: '💧', text: '每天饮水 2000ml 以上' },
    { icon: '🥩', text: '蛋白质摄入 1.6-2g/kg 体重' },
    { icon: '🥦', text: '每餐至少包含 1 种蔬菜' },
    { icon: '⏰', text: '训练后 30 分钟内补充蛋白质' }
  ]
}

function goBack() { uni.navigateBack() }
</script>

<style lang="scss" scoped>
.diet-page { @extend %page-container; padding-bottom: 48rpx; }

.page-header {
  display: flex;
  align-items: center;
  gap: 16rpx;
  margin-bottom: 32rpx;
}
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.back-btn:active { opacity: 0.6; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.target-card {
  @extend %card-glow;
  margin-bottom: 24rpx;
}
.target-row { display: flex; justify-content: space-around; }
.target-item { text-align: center; }
.target-value {
  font-size: 40rpx;
  font-weight: 800;
  background: linear-gradient(135deg, #7C4DFF, #B388FF);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.target-label { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 8rpx; }

.loading-wrap {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 80rpx 0;
}
.loading-text { font-size: $font-body; color: $text-secondary; animation: pulse 2s infinite; }

.meal-card {
  @extend %card-gradient;
  margin-bottom: 20rpx;
}
.meal-header {
  display: flex;
  align-items: center;
  gap: 12rpx;
  margin-bottom: 20rpx;
}
.meal-icon { font-size: 36rpx; }
.meal-name { font-size: $font-body; font-weight: 600; color: $text-primary; flex: 1; }
.meal-cal { font-size: $font-caption; color: #7C4DFF; font-weight: 600; }
.food-list { display: flex; flex-wrap: wrap; gap: 12rpx; }
.food-item {
  padding: 10rpx 20rpx;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 12rpx;
}
.food-text { font-size: $font-caption; color: $text-secondary; }

.tips-card {
  @extend %card-base;
  margin-bottom: 24rpx;
}
.tips-title { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; margin-bottom: 20rpx; }
.tip-item { display: flex; gap: 12rpx; margin-bottom: 16rpx; }
.tip-item:last-child { margin-bottom: 0; }
.tip-icon { font-size: 28rpx; }
.tip-text { font-size: $font-caption; color: $text-secondary; line-height: 1.6; }

.refresh-btn {
  padding: 28rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 24rpx;
  text-align: center;
}
.refresh-btn:active { background: rgba(124, 77, 255, 0.1); }
.refresh-text { font-size: $font-body; color: $text-secondary; }
</style>

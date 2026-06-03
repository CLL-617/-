<template>
  <view class="diet-page" :style="themeStore.pageStyle">
    <!-- 状态栏占位 -->
    <view :style="{ height: statusBarHeight + 'px' }"></view>

    <view class="page-header animate-fade-in-up">
      <view class="header-left">
        <text class="page-title">饮食记录</text>
        <text class="page-subtitle">管理你的营养摄入</text>
      </view>
      <view class="header-right">
        <view class="icon-btn" @click="showTargetModal = true">
          <text class="icon-btn-text">⚙️</text>
        </view>
      </view>
    </view>

    <!-- 热量概览卡片 -->
    <view class="summary-card animate-fade-in-up delay-1">
      <view class="summary-glow"></view>
      <view class="summary-content">
        <view class="summary-main">
          <text class="summary-cal">{{ dietStore.dailySummary.calories }}</text>
          <text class="summary-label">/ {{ dietStore.targets.calories }} kcal</text>
        </view>
        <view class="summary-ring">
          <view class="ring-bg">
            <text class="ring-text">{{ Math.round(dietStore.dailySummary.calories / dietStore.targets.calories * 100) }}%</text>
          </view>
        </view>
      </view>
      <view class="summary-bars">
        <view class="bar-item" v-for="n in nutrients" :key="n.key">
          <text class="bar-label">{{ n.label }}</text>
          <view class="bar-track">
            <view class="bar-fill" :style="{ width: n.percent + '%' }"></view>
          </view>
          <text class="bar-value">{{ n.current }}g / {{ n.target }}g</text>
        </view>
      </view>
    </view>

    <!-- 快捷入口 -->
    <view class="shortcuts animate-fade-in-up delay-2">
      <view class="shortcut-item" @click="goWater">
        <view class="shortcut-icon-wrap water-bg">
          <text class="shortcut-icon">💧</text>
        </view>
        <text class="shortcut-text">饮水记录</text>
      </view>
      <view class="shortcut-item" @click="goCalories">
        <view class="shortcut-icon-wrap cal-bg">
          <text class="shortcut-icon">📖</text>
        </view>
        <text class="shortcut-text">热量查询</text>
      </view>
      <view class="shortcut-item" @click="goPlan">
        <view class="shortcut-icon-wrap plan-bg">
          <text class="shortcut-icon">📋</text>
        </view>
        <text class="shortcut-text">饮食计划</text>
      </view>
      <view class="shortcut-item" @click="goCompare">
        <view class="shortcut-icon-wrap comp-bg">
          <text class="shortcut-icon">⚖️</text>
        </view>
        <text class="shortcut-text">食物对比</text>
      </view>
    </view>

    <!-- 餐食记录 -->
    <view class="section-header animate-fade-in-up delay-3">
      <text class="section-title">今日餐食</text>
    </view>
    <MealCard
      v-for="m in meals"
      :key="m.type"
      :icon="m.icon"
      :name="m.name"
      :totalCal="getMealCal(m.type)"
      :foods="getMealFoods(m.type)"
      :recordId="getMealRecord(m.type)?._id"
      @click="goAdd(m.type)"
      @delete="handleDelete"
    />

    <!-- 添加按钮 -->
    <view class="fab-container animate-fade-in-up delay-4">
      <view class="fab" @click="goAdd('lunch')">
        <text class="fab-icon">+</text>
      </view>
    </view>

    <!-- 目标设置弹窗 -->
    <view class="modal-mask" v-if="showTargetModal" @click="showTargetModal = false">
      <view class="modal-content" @click.stop>
        <text class="modal-title">饮食目标设置</text>
        <view class="modal-item">
          <text class="modal-label">每日热量 (kcal)</text>
          <input class="modal-input" type="digit" v-model="targetForm.calories" />
        </view>
        <view class="modal-item">
          <text class="modal-label">蛋白质 (g)</text>
          <input class="modal-input" type="digit" v-model="targetForm.protein" />
        </view>
        <view class="modal-item">
          <text class="modal-label">碳水 (g)</text>
          <input class="modal-input" type="digit" v-model="targetForm.carbs" />
        </view>
        <view class="modal-item">
          <text class="modal-label">脂肪 (g)</text>
          <input class="modal-input" type="digit" v-model="targetForm.fat" />
        </view>
        <view class="modal-btns">
          <view class="modal-btn auto" @click="autoCalcTargets">
            <text>自动计算</text>
          </view>
          <view class="modal-btn confirm" @click="saveTargets">
            <text>保存</text>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { computed, ref, reactive, watch, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { useDietStore } from '@/store/diet'
import { useUserStore } from '@/store/user'
import { calcNutritionPercent, calcBMR, calcTargetCalories } from '@/utils/calc'
import MealCard from '@/components/MealCard.vue'
import { useThemeStore } from '@/store/theme'

const dietStore = useDietStore()
const userStore = useUserStore()
const themeStore = useThemeStore()
const statusBarHeight = ref(20)

const showTargetModal = ref(false)
const targetForm = reactive({
  calories: 2000,
  protein: 150,
  carbs: 250,
  fat: 65
})

watch(showTargetModal, (val) => {
  if (val) {
    targetForm.calories = dietStore.targets.calories
    targetForm.protein = dietStore.targets.protein
    targetForm.carbs = dietStore.targets.carbs
    targetForm.fat = dietStore.targets.fat
  }
})

const meals = [
  { type: 'breakfast', name: '早餐', icon: '🌅' },
  { type: 'lunch', name: '午餐', icon: '☀️' },
  { type: 'dinner', name: '晚餐', icon: '🌙' },
  { type: 'snack', name: '加餐', icon: '🍎' }
]

const nutrients = computed(() => {
  const s = dietStore.dailySummary
  const t = dietStore.targets
  return [
    { key: 'protein', label: '蛋白质', current: s.protein, target: t.protein, percent: calcNutritionPercent(s.protein, t.protein) },
    { key: 'carbs', label: '碳水', current: s.carbs, target: t.carbs, percent: calcNutritionPercent(s.carbs, t.carbs) },
    { key: 'fat', label: '脂肪', current: s.fat, target: t.fat, percent: calcNutritionPercent(s.fat, t.fat) }
  ]
})

onMounted(() => {
  const sysInfo = uni.getSystemInfoSync()
  statusBarHeight.value = sysInfo.statusBarHeight || 20
})

onShow(() => {
  dietStore.loadTargets(userStore.userInfo)
  dietStore.fetchRecords()
  dietStore.fetchSummary()
})

function autoCalcTargets() {
  const u = userStore.userInfo
  if (!u?.height || !u?.currentWeight || !u?.age) {
    uni.showToast({ title: '请先完善个人资料中的年龄、身高、体重', icon: 'none' })
    return
  }
  const gender = u.gender === 'female' ? 0 : 1
  const bmr = calcBMR(u.currentWeight, u.height, u.age, gender)
  const cal = calcTargetCalories(bmr, u.activityLevel || 1.3)
  targetForm.calories = cal
  targetForm.protein = Math.round(u.currentWeight * 1.6)
  targetForm.fat = Math.round(cal * 0.25 / 9)
  targetForm.carbs = Math.round((cal - targetForm.protein * 4 - targetForm.fat * 9) / 4)
}

async function saveTargets() {
  await dietStore.saveTargets({
    calories: parseInt(targetForm.calories) || 2000,
    protein: parseInt(targetForm.protein) || 150,
    carbs: parseInt(targetForm.carbs) || 250,
    fat: parseInt(targetForm.fat) || 65
  })
  showTargetModal.value = false
  uni.showToast({ title: '保存成功', icon: 'success' })
}

function getMealRecord(type) {
  return dietStore.records.find(r => r.mealType === type)
}
function getMealCal(type) {
  return getMealRecord(type)?.totalCalories || 0
}
function getMealFoods(type) {
  return getMealRecord(type)?.foods || []
}
function handleDelete({ recordId, foodIndex }) {
  uni.showModal({
    title: '删除食物',
    content: '确定要删除这条记录吗？',
    success: async (res) => {
      if (res.confirm) {
        await dietStore.removeFood(recordId, foodIndex)
      }
    }
  })
}

function goAdd(mealType) {
  uni.navigateTo({ url: `/pages/diet/add?mealType=${mealType}` })
}
function goWater() { uni.navigateTo({ url: '/pages/diet/water' }) }
function goCalories() { uni.navigateTo({ url: '/pages/diet/calories' }) }
function goPlan() { uni.navigateTo({ url: '/pages/diet/plan' }) }
function goCompare() { uni.navigateTo({ url: '/pages/diet/compare' }) }
</script>

<style lang="scss" scoped>
.diet-page {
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
  transform: scale(0.92);
}
.icon-btn-text { font-size: 32rpx; }

/* 热量概览卡片 */
.summary-card {
  position: relative;
  background: linear-gradient(145deg, rgba(124, 77, 255, 0.12), rgba(124, 77, 255, 0.04));
  backdrop-filter: blur(24px);
  border: 1rpx solid rgba(124, 77, 255, 0.2);
  border-radius: 28rpx;
  padding: 32rpx;
  margin-bottom: 24rpx;
  overflow: hidden;
}
.summary-glow {
  position: absolute;
  top: -60rpx;
  left: 50%;
  transform: translateX(-50%);
  width: 300rpx;
  height: 300rpx;
  background: radial-gradient(circle, rgba(124, 77, 255, 0.12) 0%, transparent 70%);
  pointer-events: none;
}
.summary-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24rpx;
  position: relative;
  z-index: 1;
}
.summary-main { flex: 1; }
.summary-cal {
  font-size: 72rpx;
  font-weight: 800;
  background: linear-gradient(135deg, #7C4DFF, #B388FF);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.summary-label {
  font-size: $font-body;
  color: $text-secondary;
  margin-left: 8rpx;
}
.summary-ring { margin-left: 24rpx; }
.ring-bg {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50%;
  background: rgba(124, 77, 255, 0.15);
  border: 4rpx solid rgba(124, 77, 255, 0.3);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 0 24rpx rgba(124, 77, 255, 0.2);
}
.ring-text {
  font-size: 28rpx;
  font-weight: 700;
  color: #7C4DFF;
}
.summary-bars {
  display: flex;
  flex-direction: column;
  gap: 16rpx;
  position: relative;
  z-index: 1;
}
.bar-item { display: flex; align-items: center; gap: 16rpx; }
.bar-label { font-size: $font-caption; color: $text-secondary; width: 80rpx; }
.bar-track { flex: 1; height: 10rpx; background: rgba(255, 255, 255, 0.06); border-radius: 5rpx; overflow: hidden; }
.bar-fill {
  height: 100%;
  background: linear-gradient(90deg, #7C4DFF, #B388FF);
  border-radius: 5rpx;
  transition: width 0.5s ease;
  box-shadow: 0 0 12rpx rgba(124, 77, 255, 0.4);
}
.bar-value { font-size: $font-caption; color: $text-muted; width: 160rpx; text-align: right; }

/* 快捷入口 */
.shortcuts {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16rpx;
  margin-bottom: 28rpx;
}
.shortcut-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12rpx;
  padding: 24rpx 0;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 20rpx;
  transition: all 0.3s ease;
}
.shortcut-item:active { background: rgba(124, 77, 255, 0.1); transform: scale(0.95); }
.shortcut-icon-wrap {
  width: 64rpx;
  height: 64rpx;
  border-radius: 18rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}
.water-bg { background: rgba(66, 165, 245, 0.15); }
.cal-bg { background: rgba(255, 167, 38, 0.15); }
.plan-bg { background: rgba(124, 77, 255, 0.15); }
.comp-bg { background: rgba(102, 187, 106, 0.15); }
.shortcut-icon { font-size: 32rpx; }
.shortcut-text { font-size: 22rpx; color: $text-secondary; }

/* 区域标题 */
.section-header { margin-bottom: 20rpx; }
.section-title {
  font-size: 32rpx;
  font-weight: 700;
  color: $text-primary;
}

/* FAB */
.fab-container {
  display: flex;
  justify-content: center;
  margin-top: 32rpx;
}
.fab {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50%;
  background: linear-gradient(135deg, #7C4DFF, #6C63FF);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8rpx 32rpx rgba(124, 77, 255, 0.4);
  transition: all 0.3s ease;
}
.fab:active { transform: scale(0.9); }
.fab-icon { font-size: 48rpx; color: #fff; font-weight: 700; }

/* 弹窗 */
.modal-mask {
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(0, 0, 0, 0.7);
  backdrop-filter: blur(8rpx);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 999;
}
.modal-content {
  width: 80%;
  background: rgba(18, 22, 36, 0.95);
  backdrop-filter: blur(20px);
  border: 1rpx solid rgba(124, 77, 255, 0.15);
  border-radius: 32rpx;
  padding: 40rpx;
  box-shadow: 0 20rpx 60rpx rgba(0, 0, 0, 0.5);
}
.modal-title {
  font-size: $font-title;
  font-weight: 700;
  color: $text-primary;
  display: block;
  margin-bottom: 32rpx;
  text-align: center;
}
.modal-item { margin-bottom: 24rpx; }
.modal-label { font-size: $font-caption; color: $text-secondary; display: block; margin-bottom: 8rpx; }
.modal-input {
  width: 100%;
  height: 80rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 16rpx;
  padding: 0 24rpx;
  color: $text-primary;
  font-size: $font-body;
  box-sizing: border-box;
  transition: border-color 0.3s;
}
.modal-input:focus { border-color: rgba(124, 77, 255, 0.5); }
.modal-btns { display: flex; gap: 24rpx; margin-top: 32rpx; }
.modal-btn {
  flex: 1;
  height: 80rpx;
  border-radius: 40rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: $font-body;
  transition: all 0.3s ease;
}
.modal-btn:active { transform: scale(0.95); }
.modal-btn.auto {
  background: rgba(255, 255, 255, 0.06);
  color: $text-primary;
  border: 1rpx solid rgba(255, 255, 255, 0.08);
}
.modal-btn.confirm {
  background: linear-gradient(135deg, #7C4DFF, #6C63FF);
  color: #fff;
  font-weight: 700;
  box-shadow: 0 4rpx 16rpx rgba(124, 77, 255, 0.4);
}
</style>

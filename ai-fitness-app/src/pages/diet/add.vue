<template>
  <view class="add-page" :style="themeStore.pageStyle">
    <view class="search-bar">
      <input class="search-input" v-model="keyword" placeholder="搜索食物" @input="onSearch" />
    </view>

    <view class="food-list">
      <view class="food-item" v-for="f in showFoods" :key="f._id" @click="selectFood(f)">
        <view class="food-info">
          <text class="food-name">{{ f.name }}</text>
          <text class="food-meta">{{ f.calories }}kcal/100g · 蛋白{{ f.protein }}g</text>
        </view>
        <text class="food-cat">{{ f.category }}</text>
      </view>
    </view>

    <view class="selected-card" v-if="selected">
      <text class="selected-name">{{ selected.name }}</text>
      <view class="amount-row">
        <text class="amount-label">数量</text>
        <view class="amount-control">
          <view class="amount-btn" @click="amount = Math.max(1, amount - 1)">-</view>
          <text class="amount-value">{{ amount }}{{ selected.unit }}</text>
          <view class="amount-btn" @click="amount++">+</view>
        </view>
      </view>
      <view class="cal-preview">
        <text>约 {{ Math.round(selected.calories * amount * selected.unitWeight / 100) }} kcal</text>
      </view>
      <button class="confirm-btn" @click="handleConfirm">确认添加</button>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import { searchFood, addDietFood } from '@/api/diet'
import { getToday } from '@/utils/date'
import { useThemeStore } from '@/store/theme'

const themeStore = useThemeStore()
const keyword = ref('')
const foods = ref([])
const selected = ref(null)
const amount = ref(1)
const mealType = ref('lunch')

const showFoods = computed(() => foods.value)

onLoad((options) => {
  mealType.value = options.mealType || 'lunch'
  loadHotFoods()
})

async function loadHotFoods() {
  const res = await searchFood('')
  foods.value = res?.data || []
}

async function onSearch() {
  if (!keyword.value) { loadHotFoods(); return }
  const res = await searchFood(keyword.value)
  foods.value = res?.data || []
}

function selectFood(f) {
  selected.value = f
  amount.value = 1
}

async function handleConfirm() {
  if (!selected.value) return
  const f = selected.value
  const cal = Math.round(f.calories * amount.value * f.unitWeight / 100)
  const protein = +(f.protein * amount.value * f.unitWeight / 100).toFixed(1)
  const carbs = +(f.carbs * amount.value * f.unitWeight / 100).toFixed(1)
  const fat = +(f.fat * amount.value * f.unitWeight / 100).toFixed(1)

  try {
    await addDietFood(getToday(), mealType.value, {
      foodId: f._id,
      name: f.name,
      amount: amount.value,
      unit: f.unit,
      calories: cal,
      protein,
      carbs,
      fat
    })
    uni.showToast({ title: '添加成功', icon: 'success' })
    setTimeout(() => uni.navigateBack(), 1000)
  } catch (e) {
    uni.showToast({ title: '添加失败', icon: 'none' })
  }
}
</script>

<style lang="scss" scoped>
.add-page { @extend %page-container; }
.search-bar { margin-bottom: 24rpx; }
.search-input {
  width: 100%;
  height: 88rpx;
  background: rgba(255, 255, 255, 0.06);
  backdrop-filter: blur(10px);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 44rpx;
  padding: 0 32rpx;
  color: $text-primary;
  font-size: $font-body;
  transition: border-color 0.3s;
}
.search-input:focus { border-color: rgba(255, 255, 255, 0.3); }
.food-list { margin-bottom: 32rpx; }
.food-item {
  @extend %card-gradient;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12rpx;
  transition: all 0.3s ease;
}
.food-item:active { transform: scale(0.98); }
.food-name { font-size: $font-body; color: $text-primary; display: block; font-weight: 500; }
.food-meta { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 8rpx; }
.food-cat { font-size: $font-caption; color: $text-muted; background: rgba(255, 255, 255, 0.06); padding: 4rpx 16rpx; border-radius: 8rpx; }
.selected-card {
  @extend %card-glow;
  border: 2rpx solid rgba(255, 255, 255, 0.3);
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  border-radius: 32rpx 32rpx 0 0;
  padding-bottom: 48rpx;
  backdrop-filter: blur(20px);
}
.selected-name {
  font-size: $font-title;
  font-weight: 700;
  color: $text-primary;
  display: block;
  margin-bottom: 24rpx;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.amount-row { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24rpx; }
.amount-label { font-size: $font-body; color: $text-secondary; }
.amount-control { display: flex; align-items: center; gap: 32rpx; }
.amount-btn {
  width: 72rpx;
  height: 72rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.06);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 36rpx;
  color: $accent;
  transition: all 0.2s;
}
.amount-btn:active { background: rgba(255, 255, 255, 0.15); transform: scale(0.9); }
.amount-value {
  font-size: 40rpx;
  font-weight: 700;
  color: $text-primary;
  min-width: 100rpx;
  text-align: center;
}
.cal-preview {
  text-align: center;
  margin-bottom: 24rpx;
  font-size: $font-body;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  font-weight: 600;
}
.confirm-btn {
  width: 100%;
  height: 88rpx;
  background: $gradient-accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 44rpx;
  box-shadow: 0 8rpx 32rpx rgba(255, 255, 255, 0.3);
  transition: all 0.3s ease;
}
.confirm-btn:active { transform: scale(0.97); }
</style>

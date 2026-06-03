<template>
  <view class="cal-page" :style="themeStore.pageStyle">
    <view class="cal-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">食物热量查询</text>
      </view>
    </view>

    <!-- Search -->
    <view class="search-card animate-fade-in-up delay-1">
      <view class="search-bar">
        <text class="search-icon">🔍</text>
        <input class="search-input" v-model="keyword" placeholder="搜索食物名称" @confirm="doSearch" />
        <text class="search-clear" v-if="keyword" @click="clearSearch">✕</text>
      </view>
    </view>

    <!-- Category Tabs -->
    <scroll-view class="tabs-scroll animate-fade-in-up delay-1" scroll-x v-if="!keyword">
      <view class="tabs-inner">
        <view
          class="tab-item"
          :class="{ active: activeTab === cat }"
          v-for="cat in categories"
          :key="cat"
          @click="activeTab = cat"
        >
          <text class="tab-text">{{ cat }}</text>
        </view>
      </view>
    </scroll-view>

    <!-- Results -->
    <view class="food-list animate-fade-in-up delay-2">
      <view class="food-card" v-for="food in displayFoods" :key="food._id" @click="showDetail(food)">
        <view class="food-main">
          <text class="food-name">{{ food.name }}</text>
          <text class="food-cat">{{ food.category }}</text>
        </view>
        <view class="food-cal">
          <text class="cal-value">{{ food.calories }}</text>
          <text class="cal-unit">kcal/{{ food.per || '100g' }}</text>
        </view>
      </view>
      <view class="empty-state" v-if="!displayFoods.length && !loading">
        <text class="empty-text">{{ keyword ? '未找到相关食物' : '暂无数据' }}</text>
      </view>
    </view>

    <!-- Detail Modal -->
    <view class="modal-mask" v-if="detailFood" @click="detailFood = null">
      <view class="modal-content" @click.stop>
        <text class="modal-name">{{ detailFood.name }}</text>
        <text class="modal-cat">{{ detailFood.category }} · {{ detailFood.per || '每100g' }}</text>
        <view class="modal-grid">
          <view class="modal-stat">
            <text class="stat-value">{{ detailFood.calories }}</text>
            <text class="stat-label">热量 (kcal)</text>
          </view>
          <view class="modal-stat">
            <text class="stat-value">{{ detailFood.protein || '--' }}</text>
            <text class="stat-label">蛋白质 (g)</text>
          </view>
          <view class="modal-stat">
            <text class="stat-value">{{ detailFood.carbs || '--' }}</text>
            <text class="stat-label">碳水 (g)</text>
          </view>
          <view class="modal-stat">
            <text class="stat-value">{{ detailFood.fat || '--' }}</text>
            <text class="stat-label">脂肪 (g)</text>
          </view>
        </view>
        <view class="modal-extra" v-if="detailFood.fiber || detailFood.sodium">
          <text class="extra-item" v-if="detailFood.fiber">膳食纤维: {{ detailFood.fiber }}g</text>
          <text class="extra-item" v-if="detailFood.sodium">钠: {{ detailFood.sodium }}mg</text>
        </view>
        <view class="modal-close" @click="detailFood = null">
          <text class="close-text">关闭</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { searchFood, getFoodCategories } from '@/api/diet'
import { useThemeStore } from '@/store/theme'

const themeStore = useThemeStore()
const keyword = ref('')
const allFoods = ref([])
const categorized = ref({})
const categories = ref([])
const activeTab = ref('')
const detailFood = ref(null)
const loading = ref(false)

const displayFoods = computed(() => {
  if (keyword.value) return allFoods.value
  if (!activeTab.value) return []
  return categorized.value[activeTab.value] || []
})

onMounted(async () => {
  loading.value = true
  const res = await getFoodCategories()
  if (res?.data) {
    categorized.value = res.data
    categories.value = Object.keys(res.data)
    if (categories.value.length) activeTab.value = categories.value[0]
  }
  if (res?.all) allFoods.value = res.all
  loading.value = false
})

async function doSearch() {
  if (!keyword.value.trim()) return
  loading.value = true
  const res = await searchFood(keyword.value.trim())
  if (res?.data) allFoods.value = res.data
  loading.value = false
}

function clearSearch() {
  keyword.value = ''
}

function showDetail(food) {
  detailFood.value = food
}

function goBack() {
  uni.navigateBack()
}
</script>

<style lang="scss" scoped>
.cal-page { @extend %page-container; }
.cal-header { margin-bottom: 24rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.search-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.search-bar {
  display: flex;
  align-items: center;
  gap: 16rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 40rpx;
  padding: 0 24rpx;
  height: 80rpx;
}
.search-icon { font-size: 32rpx; }
.search-input {
  flex: 1;
  height: 80rpx;
  color: $text-primary;
  font-size: $font-body;
}
.search-clear {
  font-size: 28rpx;
  color: $text-muted;
  padding: 8rpx;
}

.tabs-scroll {
  margin-bottom: $card-gap;
  white-space: nowrap;
}
.tabs-inner {
  display: inline-flex;
  gap: 16rpx;
  padding: 4rpx 0;
}
.tab-item {
  display: inline-flex;
  padding: 16rpx 32rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 32rpx;
  transition: all 0.3s ease;
}
.tab-item.active {
  background: $gradient-accent;
  border-color: transparent;
}
.tab-text {
  font-size: $font-caption;
  color: $text-primary;
  white-space: nowrap;
}
.tab-item.active .tab-text { color: $bg-primary; font-weight: 600; }

.food-list { display: flex; flex-direction: column; gap: 16rpx; }
.food-card {
  @extend %card-glow;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0;
}
.food-main { flex: 1; }
.food-name { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; }
.food-cat { font-size: $font-caption; color: $text-muted; display: block; margin-top: 6rpx; }
.food-cal { text-align: right; }
.cal-value {
  font-size: 40rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.cal-unit { font-size: 20rpx; color: $text-muted; display: block; }

.empty-state { padding: 80rpx 0; text-align: center; }
.empty-text { font-size: $font-caption; color: $text-muted; }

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
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 32rpx;
  padding: 40rpx;
  box-shadow: 0 20rpx 60rpx rgba(0, 0, 0, 0.5);
}
.modal-name {
  font-size: 44rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
  text-align: center;
}
.modal-cat { font-size: $font-caption; color: $text-muted; display: block; text-align: center; margin-top: 8rpx; margin-bottom: 32rpx; }
.modal-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24rpx;
}
.modal-stat {
  text-align: center;
  padding: 20rpx;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 16rpx;
}
.stat-value {
  font-size: 40rpx;
  font-weight: 700;
  color: $text-primary;
  display: block;
}
.stat-label { font-size: 20rpx; color: $text-muted; display: block; margin-top: 4rpx; }
.modal-extra {
  margin-top: 24rpx;
  display: flex;
  flex-wrap: wrap;
  gap: 16rpx;
  justify-content: center;
}
.extra-item {
  font-size: $font-caption;
  color: $text-secondary;
  background: rgba(255, 255, 255, 0.04);
  padding: 8rpx 20rpx;
  border-radius: 20rpx;
}
.modal-close {
  margin-top: 32rpx;
  height: 80rpx;
  background: $gradient-accent;
  border-radius: 40rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}
.close-text { font-size: $font-body; color: $bg-primary; font-weight: 700; }
</style>

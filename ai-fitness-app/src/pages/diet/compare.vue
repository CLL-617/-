<template>
  <view class="compare-page" :style="themeStore.pageStyle">
    <view class="compare-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">食物对比</text>
      </view>
    </view>

    <!-- Food Selectors -->
    <view class="select-row animate-fade-in-up delay-1">
      <view class="select-card" :class="{ selected: foodA }" @click="pickFood('A')">
        <text class="select-icon" v-if="!foodA">+</text>
        <text class="select-name" v-else>{{ foodA.name }}</text>
        <text class="select-hint" v-if="!foodA">选择食物 A</text>
      </view>
      <text class="vs-text">VS</text>
      <view class="select-card" :class="{ selected: foodB }" @click="pickFood('B')">
        <text class="select-icon" v-if="!foodB">+</text>
        <text class="select-name" v-else>{{ foodB.name }}</text>
        <text class="select-hint" v-if="!foodB">选择食物 B</text>
      </view>
    </view>

    <!-- Comparison Result -->
    <view v-if="foodA && foodB" class="result-section animate-fade-in-up delay-2">
      <!-- Bar Chart -->
      <view class="chart-card">
        <text class="card-title">营养对比</text>
        <view class="chart-bars">
          <view class="chart-row" v-for="n in nutrients" :key="n.key">
            <text class="chart-label">{{ n.label }}</text>
            <view class="chart-pair">
              <view class="chart-bar-wrap left">
                <view class="chart-bar-fill a" :style="{ width: n.aPercent + '%' }"></view>
              </view>
              <text class="chart-val a-val">{{ n.a }}{{ n.unit }}</text>
            </view>
            <view class="chart-pair">
              <view class="chart-bar-wrap right">
                <view class="chart-bar-fill b" :style="{ width: n.bPercent + '%' }"></view>
              </view>
              <text class="chart-val b-val">{{ n.b }}{{ n.unit }}</text>
            </view>
          </view>
        </view>
        <view class="chart-legend">
          <view class="legend-item">
            <view class="legend-dot a"></view>
            <text class="legend-text">{{ foodA.name }}</text>
          </view>
          <view class="legend-item">
            <view class="legend-dot b"></view>
            <text class="legend-text">{{ foodB.name }}</text>
          </view>
        </view>
      </view>

      <!-- Detail Cards -->
      <view class="detail-row">
        <view class="detail-card a-card">
          <text class="detail-name">{{ foodA.name }}</text>
          <view class="detail-grid">
            <view class="dg-item" v-for="n in nutrients" :key="n.key">
              <text class="dg-val">{{ n.a }}</text>
              <text class="dg-label">{{ n.label }}{{ n.unit }}</text>
            </view>
          </view>
        </view>
        <view class="detail-card b-card">
          <text class="detail-name">{{ foodB.name }}</text>
          <view class="detail-grid">
            <view class="dg-item" v-for="n in nutrients" :key="n.key">
              <text class="dg-val">{{ n.b }}</text>
              <text class="dg-label">{{ n.label }}{{ n.unit }}</text>
            </view>
          </view>
        </view>
      </view>

      <!-- Winner Summary -->
      <view class="winner-card">
        <text class="card-title">对比结论</text>
        <view class="winner-list">
          <view class="winner-item" v-for="w in winners" :key="w.label">
            <text class="wi-label">{{ w.label }}</text>
            <text class="wi-winner" :class="w.winner === 'A' ? 'a-color' : 'b-color'">
              {{ w.winner === 'A' ? foodA.name : foodB.name }} 更{{ w.better }}
            </text>
          </view>
        </view>
      </view>
    </view>

    <!-- Empty State -->
    <view v-else class="empty-state animate-fade-in-up delay-2">
      <text class="empty-icon">⚖️</text>
      <text class="empty-text">选择两种食物开始对比</text>
    </view>

    <!-- Food Picker Modal -->
    <view class="modal-mask" v-if="showPicker" @click="showPicker = false">
      <view class="modal-content" @click.stop>
        <text class="modal-title">选择食物 {{ pickSlot }}</text>
        <view class="picker-search">
          <input class="picker-input" v-model="keyword" placeholder="搜索食物" @confirm="doSearch" />
        </view>
        <scroll-view scroll-y class="picker-list">
          <view class="picker-item" v-for="f in foods" :key="f._id" @click="selectFood(f)">
            <view class="pi-left">
              <text class="pi-name">{{ f.name }}</text>
              <text class="pi-cat">{{ f.category }}</text>
            </view>
            <text class="pi-cal">{{ f.calories }}kcal</text>
          </view>
        </scroll-view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'
import { searchFood } from '@/api/diet'
import { useThemeStore } from '@/store/theme'

const themeStore = useThemeStore()
const foodA = ref(null)
const foodB = ref(null)
const showPicker = ref(false)
const pickSlot = ref('A')
const keyword = ref('')
const foods = ref([])

const nutrients = computed(() => {
  if (!foodA.value || !foodB.value) return []
  const a = foodA.value, b = foodB.value
  const fields = [
    { key: 'calories', label: '热量', unit: 'kcal' },
    { key: 'protein', label: '蛋白质', unit: 'g' },
    { key: 'carbs', label: '碳水', unit: 'g' },
    { key: 'fat', label: '脂肪', unit: 'g' }
  ]
  return fields.map(f => {
    const aVal = a[f.key] || 0
    const bVal = b[f.key] || 0
    const max = Math.max(aVal, bVal, 1)
    return {
      ...f,
      a: aVal,
      b: bVal,
      aPercent: (aVal / max) * 100,
      bPercent: (bVal / max) * 100
    }
  })
})

const winners = computed(() => {
  if (!foodA.value || !foodB.value) return []
  const a = foodA.value, b = foodB.value
  return [
    { label: '更低热量', winner: (a.calories || 0) <= (b.calories || 0) ? 'A' : 'B', better: '低' },
    { label: '更高蛋白', winner: (a.protein || 0) >= (b.protein || 0) ? 'A' : 'B', better: '高' },
    { label: '更低脂肪', winner: (a.fat || 0) <= (b.fat || 0) ? 'A' : 'B', better: '低' },
    { label: '更低碳水', winner: (a.carbs || 0) <= (b.carbs || 0) ? 'A' : 'B', better: '低' }
  ]
})

function pickFood(slot) {
  pickSlot.value = slot
  keyword.value = ''
  foods.value = []
  showPicker.value = true
  doSearch()
}

async function doSearch() {
  const res = await searchFood(keyword.value)
  if (res?.data) foods.value = res.data
}

function selectFood(f) {
  if (pickSlot.value === 'A') foodA.value = f
  else foodB.value = f
  showPicker.value = false
}

function goBack() { uni.navigateBack() }
</script>

<style lang="scss" scoped>
.compare-page { @extend %page-container; }
.compare-header { margin-bottom: 24rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.select-row {
  display: flex;
  align-items: center;
  gap: 16rpx;
  margin-bottom: $card-gap;
}
.select-card {
  flex: 1;
  @extend %card-glow;
  text-align: center;
  min-height: 120rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  margin-bottom: 0;
  transition: all 0.3s ease;
}
.select-card.selected { border-color: rgba(255, 255, 255, 0.15); }
.select-icon { font-size: 48rpx; color: $text-muted; }
.select-name { font-size: $font-body; font-weight: 600; color: $text-primary; }
.select-hint { font-size: $font-caption; color: $text-muted; margin-top: 4rpx; }
.vs-text {
  font-size: 28rpx;
  font-weight: 800;
  color: $text-muted;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.result-section { display: flex; flex-direction: column; gap: $card-gap; }

.chart-card {
  @extend %card-gradient;
}
.card-title { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; margin-bottom: 24rpx; }
.chart-bars { display: flex; flex-direction: column; gap: 24rpx; }
.chart-row { display: flex; align-items: center; gap: 12rpx; }
.chart-label { font-size: $font-caption; color: $text-secondary; min-width: 80rpx; }
.chart-pair { flex: 1; display: flex; align-items: center; gap: 8rpx; }
.chart-bar-wrap {
  flex: 1;
  height: 16rpx;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 8rpx;
  overflow: hidden;
}
.chart-bar-fill {
  height: 100%;
  border-radius: 8rpx;
  transition: width 0.5s ease;
}
.chart-bar-fill.a { background: rgba(255, 255, 255, 0.8); }
.chart-bar-fill.b { background: rgba(255, 255, 255, 0.4); }
.chart-val { font-size: 20rpx; min-width: 70rpx; }
.a-val { color: $text-primary; text-align: right; }
.b-val { color: $text-secondary; text-align: right; }

.chart-legend {
  display: flex;
  justify-content: center;
  gap: 32rpx;
  margin-top: 24rpx;
  padding-top: 20rpx;
  border-top: 1rpx solid rgba(255, 255, 255, 0.06);
}
.legend-item { display: flex; align-items: center; gap: 8rpx; }
.legend-dot {
  width: 16rpx;
  height: 16rpx;
  border-radius: 4rpx;
}
.legend-dot.a { background: rgba(255, 255, 255, 0.8); }
.legend-dot.b { background: rgba(255, 255, 255, 0.4); }
.legend-text { font-size: $font-caption; color: $text-secondary; }

.detail-row { display: flex; gap: 16rpx; }
.detail-card {
  flex: 1;
  @extend %card-glow;
  margin-bottom: 0;
}
.detail-name {
  font-size: $font-body;
  font-weight: 700;
  display: block;
  margin-bottom: 16rpx;
  text-align: center;
}
.a-card .detail-name { color: $text-primary; }
.b-card .detail-name { color: $text-secondary; }
.detail-grid { display: flex; flex-direction: column; gap: 12rpx; }
.dg-item { display: flex; justify-content: space-between; align-items: center; }
.dg-val { font-size: 32rpx; font-weight: 700; color: $text-primary; }
.dg-label { font-size: 20rpx; color: $text-muted; }

.winner-card {
  @extend %card-gradient;
}
.winner-list { display: flex; flex-direction: column; gap: 16rpx; }
.winner-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16rpx;
  background: rgba(255, 255, 255, 0.03);
  border-radius: 12rpx;
}
.wi-label { font-size: $font-caption; color: $text-secondary; }
.wi-winner { font-size: $font-body; font-weight: 600; }
.a-color { color: $text-primary; }
.b-color { color: $text-secondary; }

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 120rpx 0;
}
.empty-icon { font-size: 80rpx; margin-bottom: 20rpx; }
.empty-text { font-size: $font-body; color: $text-muted; }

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
  width: 85%;
  height: 60vh;
  background: rgba(18, 22, 36, 0.95);
  backdrop-filter: blur(20px);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 32rpx;
  padding: 40rpx;
  box-shadow: 0 20rpx 60rpx rgba(0, 0, 0, 0.5);
  display: flex;
  flex-direction: column;
}
.modal-title {
  font-size: $font-title;
  font-weight: 700;
  color: $text-primary;
  display: block;
  margin-bottom: 24rpx;
  text-align: center;
}
.picker-search { margin-bottom: 16rpx; }
.picker-input {
  height: 72rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 36rpx;
  padding: 0 24rpx;
  color: $text-primary;
  font-size: $font-body;
}
.picker-list { flex: 1; }
.picker-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20rpx 16rpx;
  border-bottom: 1rpx solid rgba(255, 255, 255, 0.04);
  transition: background 0.2s;
}
.picker-item:active { background: rgba(255, 255, 255, 0.05); }
.pi-left { flex: 1; }
.pi-name { font-size: $font-body; color: $text-primary; display: block; }
.pi-cat { font-size: 20rpx; color: $text-muted; display: block; margin-top: 4rpx; }
.pi-cal { font-size: $font-caption; color: $text-secondary; }
</style>

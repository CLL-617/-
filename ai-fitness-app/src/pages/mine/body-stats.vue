<template>
  <view class="body-page" :style="themeStore.pageStyle">
    <view class="body-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">身体数据</text>
      </view>
    </view>

    <!-- Weight Chart -->
    <view class="chart-card animate-fade-in-up delay-1">
      <text class="card-title">体重趋势</text>
      <view v-if="weightData.length >= 2" class="chart-area">
        <LineChart :data="weightData" unit="kg" :height="200" />
      </view>
      <view v-else class="chart-empty">
        <text class="chart-empty-text">至少需要 2 天打卡数据才能显示趋势</text>
      </view>
      <view class="weight-stats" v-if="weightData.length">
        <view class="ws-item">
          <text class="ws-value">{{ currentWeight }}</text>
          <text class="ws-label">当前 kg</text>
        </view>
        <view class="ws-divider"></view>
        <view class="ws-item">
          <text class="ws-value">{{ minWeight }}</text>
          <text class="ws-label">最低 kg</text>
        </view>
        <view class="ws-divider"></view>
        <view class="ws-item">
          <text class="ws-value">{{ maxWeight }}</text>
          <text class="ws-label">最高 kg</text>
        </view>
      </view>
    </view>

    <!-- BMI -->
    <view class="bmi-card animate-fade-in-up delay-2">
      <view class="bmi-row">
        <text class="bmi-label">当前 BMI</text>
        <text class="bmi-value">{{ bmi }}</text>
      </view>
      <view class="bmi-bar">
        <view class="bmi-track">
          <view class="bmi-marker" :style="{ left: bmiPosition + '%' }"></view>
        </view>
        <view class="bmi-labels">
          <text class="bmi-tag">偏瘦</text>
          <text class="bmi-tag">正常</text>
          <text class="bmi-tag">偏胖</text>
          <text class="bmi-tag">肥胖</text>
        </view>
      </view>
    </view>

    <!-- Body Measurements -->
    <view class="measure-card animate-fade-in-up delay-3">
      <text class="card-title">围度记录 (cm)</text>
      <view class="measure-grid">
        <view class="measure-item" v-for="m in measures" :key="m.key">
          <text class="measure-label">{{ m.label }}</text>
          <input class="measure-input" type="digit" v-model="m.value" :placeholder="'输入' + m.label" />
        </view>
      </view>
      <button class="save-btn" @click="saveMeasurements">保存围度</button>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useUserStore } from '@/store/user'
import { useThemeStore } from '@/store/theme'
import { getCheckinHistory } from '@/api/checkin'
import { updateProfile } from '@/api/user'
import { calcBMI } from '@/utils/calc'
import { formatDate } from '@/utils/date'
import LineChart from '@/components/LineChart.vue'

const userStore = useUserStore()
const themeStore = useThemeStore()
const weightData = ref([])
const measures = ref([
  { key: 'chest', label: '胸围', value: '' },
  { key: 'waist', label: '腰围', value: '' },
  { key: 'hips', label: '臀围', value: '' },
  { key: 'arms', label: '臂围', value: '' }
])

const currentWeight = computed(() => {
  if (!weightData.value.length) return '--'
  return weightData.value[weightData.value.length - 1].value
})
const minWeight = computed(() => {
  if (!weightData.value.length) return '--'
  return Math.min(...weightData.value.map(d => d.value))
})
const maxWeight = computed(() => {
  if (!weightData.value.length) return '--'
  return Math.max(...weightData.value.map(d => d.value))
})

const bmi = computed(() => {
  const w = parseFloat(currentWeight.value)
  const h = userStore.userInfo?.height
  return calcBMI(w, h)
})

const bmiPosition = computed(() => {
  const val = bmi.value
  if (!val) return 0
  if (val < 18.5) return (val / 18.5) * 25
  if (val < 24) return 25 + ((val - 18.5) / 5.5) * 25
  if (val < 28) return 50 + ((val - 24) / 4) * 25
  return 75 + Math.min((val - 28) / 10, 1) * 25
})

onMounted(async () => {
  await userStore.fetchProfile()
  await loadWeightData()
  loadMeasurements()
})

async function loadWeightData() {
  const months = []
  const now = new Date()
  for (let i = 0; i < 3; i++) {
    const d = new Date(now.getFullYear(), now.getMonth() - i, 1)
    months.push(formatDate(d, 'YYYY-MM'))
  }

  const allRecords = []
  for (const month of months) {
    const res = await getCheckinHistory(month)
    if (res?.data) allRecords.push(...res.data)
  }

  allRecords.sort((a, b) => a.date.localeCompare(b.date))
  weightData.value = allRecords
    .filter(r => r.weight)
    .map(r => ({ label: r.date, value: r.weight }))
}

function loadMeasurements() {
  const u = userStore.userInfo
  if (!u) return
  measures.value.forEach(m => {
    if (u[m.key]) m.value = u[m.key]
  })
}

async function saveMeasurements() {
  const data = {}
  measures.value.forEach(m => {
    if (m.value) data[m.key] = parseFloat(m.value)
  })
  try {
    await updateProfile(data)
    await userStore.fetchProfile()
    uni.showToast({ title: '保存成功', icon: 'success' })
  } catch (e) {
    uni.showToast({ title: '保存失败', icon: 'none' })
  }
}

function goBack() {
  uni.navigateBack()
}
</script>

<style lang="scss" scoped>
.body-page { @extend %page-container; }
.body-header { margin-bottom: 32rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.chart-card {
  @extend %card-glow;
  margin-bottom: $card-gap;
  position: relative;
  overflow: hidden;
}
.card-title { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; margin-bottom: 24rpx; }
.chart-area { margin: 0 -16rpx; }
.chart-empty { padding: 48rpx 0; text-align: center; }
.chart-empty-text { font-size: $font-caption; color: $text-muted; }

.weight-stats {
  display: flex;
  align-items: center;
  justify-content: space-around;
  margin-top: 24rpx;
  padding-top: 24rpx;
  border-top: 1rpx solid rgba(255, 255, 255, 0.06);
}
.ws-item { text-align: center; }
.ws-value {
  font-size: 40rpx;
  font-weight: 700;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.ws-label { font-size: 20rpx; color: $text-muted; display: block; margin-top: 4rpx; }
.ws-divider { width: 1rpx; height: 48rpx; background: rgba(255, 255, 255, 0.06); }

.bmi-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.bmi-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24rpx;
}
.bmi-label { font-size: $font-body; color: $text-secondary; }
.bmi-value {
  font-size: 48rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.bmi-bar { margin-top: 8rpx; }
.bmi-track {
  height: 8rpx;
  background: linear-gradient(90deg, #4FC3F7 0%, #81C784 25%, #FFD54F 50%, #FF8A65 75%, #E57373 100%);
  border-radius: 4rpx;
  position: relative;
}
.bmi-marker {
  position: absolute;
  top: -6rpx;
  width: 20rpx;
  height: 20rpx;
  border-radius: 50%;
  background: #FFFFFF;
  border: 3rpx solid $bg-primary;
  box-shadow: 0 0 8rpx rgba(255, 255, 255, 0.5);
  transform: translateX(-50%);
  transition: left 0.3s ease;
}
.bmi-labels {
  display: flex;
  justify-content: space-between;
  margin-top: 12rpx;
}
.bmi-tag { font-size: 18rpx; color: $text-muted; }

.measure-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.measure-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20rpx;
  margin-bottom: 24rpx;
}
.measure-item { display: flex; flex-direction: column; gap: 8rpx; }
.measure-label { font-size: $font-caption; color: $text-secondary; }
.measure-input {
  height: 80rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 12rpx;
  padding: 0 20rpx;
  color: $text-primary;
  font-size: $font-body;
  transition: border-color 0.3s;
}
.measure-input:focus { border-color: rgba(255, 255, 255, 0.2); }

.save-btn {
  width: 100%;
  height: 88rpx;
  background: $gradient-accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 44rpx;
  box-shadow: 0 8rpx 32rpx rgba(255, 255, 255, 0.15);
  transition: all 0.3s ease;
}
.save-btn:active { transform: scale(0.97); }
</style>

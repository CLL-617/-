<template>
  <view class="sleep-page" :style="themeStore.pageStyle">
    <view class="sleep-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">睡眠记录</text>
      </view>
    </view>

    <!-- Summary Card -->
    <view class="summary-card animate-fade-in-up delay-1">
      <view class="sum-row">
        <view class="sum-item">
          <text class="sum-val">{{ avgSleep }}</text>
          <text class="sum-label">平均睡眠 (小时)</text>
        </view>
        <view class="sum-divider"></view>
        <view class="sum-item">
          <text class="sum-val">{{ avgQuality }}</text>
          <text class="sum-label">平均质量</text>
        </view>
        <view class="sum-divider"></view>
        <view class="sum-item">
          <text class="sum-val">{{ totalDays }}</text>
          <text class="sum-label">记录天数</text>
        </view>
      </view>
    </view>

    <!-- Weekly Chart -->
    <view class="chart-card animate-fade-in-up delay-2" v-if="weekData.length">
      <text class="card-title">近 7 天睡眠时长</text>
      <view class="week-chart">
        <view class="wk-bar" v-for="d in weekData" :key="d.date">
          <view class="wk-bg">
            <view class="wk-fill" :style="{ height: Math.min((d.hours / 10) * 100, 100) + '%' }"></view>
          </view>
          <text class="wk-hours">{{ d.hours ? d.hours.toFixed(1) + 'h' : '-' }}</text>
          <text class="wk-date">{{ d.date.slice(5) }}</text>
        </view>
      </view>
    </view>

    <!-- Add Record -->
    <view class="add-card animate-fade-in-up delay-3">
      <text class="card-title">记录今日睡眠</text>

      <view class="time-row">
        <view class="time-item">
          <text class="time-label">入睡时间</text>
          <picker mode="time" :value="sleepTime" @change="onSleepChange">
            <view class="time-picker">
              <text class="time-val">{{ sleepTime || '点击选择' }}</text>
            </view>
          </picker>
        </view>
        <text class="time-arrow">→</text>
        <view class="time-item">
          <text class="time-label">起床时间</text>
          <picker mode="time" :value="wakeTime" @change="onWakeChange">
            <view class="time-picker">
              <text class="time-val">{{ wakeTime || '点击选择' }}</text>
            </view>
          </picker>
        </view>
      </view>

      <view class="duration-display" v-if="duration">
        <text class="dur-val">睡眠时长：{{ duration }} 小时</text>
      </view>

      <view class="quality-row">
        <text class="quality-label">睡眠质量</text>
        <view class="stars">
          <text
            class="star"
            v-for="i in 5"
            :key="i"
            :class="{ active: i <= quality }"
            @click="quality = i"
          >{{ i <= quality ? '★' : '☆' }}</text>
        </view>
      </view>

      <button class="save-btn" @click="saveRecord">保存记录</button>
    </view>

    <!-- History -->
    <view class="history-card animate-fade-in-up delay-4" v-if="records.length">
      <text class="card-title">历史记录</text>
      <view class="history-list">
        <view class="hist-item" v-for="r in records" :key="r._id">
          <view class="hist-left">
            <text class="hist-date">{{ r.date }}</text>
            <text class="hist-time">{{ r.sleepTime }} - {{ r.wakeTime }}</text>
          </view>
          <view class="hist-right">
            <text class="hist-hours">{{ r.hours.toFixed(1) }}h</text>
            <text class="hist-stars">
              <text v-for="i in 5" :key="i" :class="{ active: i <= r.quality }">{{ i <= r.quality ? '★' : '☆' }}</text>
            </text>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useThemeStore } from '@/store/theme'
import { getToday, formatDate } from '@/utils/date'

const themeStore = useThemeStore()

const sleepTime = ref('23:00')
const wakeTime = ref('07:00')
const quality = ref(3)
const records = ref([])
const weekData = ref([])

const duration = computed(() => {
  if (!sleepTime.value || !wakeTime.value) return null
  const [sh, sm] = sleepTime.value.split(':').map(Number)
  const [wh, wm] = wakeTime.value.split(':').map(Number)
  let diff = (wh * 60 + wm) - (sh * 60 + sm)
  if (diff < 0) diff += 24 * 60
  return (diff / 60).toFixed(1)
})

const avgSleep = computed(() => {
  if (!records.value.length) return '--'
  const avg = records.value.reduce((s, r) => s + r.hours, 0) / records.value.length
  return avg.toFixed(1)
})

const avgQuality = computed(() => {
  if (!records.value.length) return '--'
  const avg = records.value.reduce((s, r) => s + r.quality, 0) / records.value.length
  return avg.toFixed(1) + '★'
})

const totalDays = computed(() => records.value.length)

onMounted(async () => {
  await loadRecords()
  buildWeekData()
})

async function loadRecords() {
  try {
    const res = await wx.cloud.callFunction({
      name: 'sleep',
      data: { action: 'getRecords', days: 30 }
    })
    if (res.result?.data) records.value = res.result.data
  } catch (e) {
    // Sleep cloud function may not exist yet
  }
}

function buildWeekData() {
  const now = new Date()
  const days = []
  for (let i = 6; i >= 0; i--) {
    const d = new Date(now)
    d.setDate(d.getDate() - i)
    const dateStr = formatDate(d)
    const record = records.value.find(r => r.date === dateStr)
    days.push({ date: dateStr, hours: record?.hours || 0 })
  }
  weekData.value = days
}

function onSleepChange(e) { sleepTime.value = e.detail.value }
function onWakeChange(e) { wakeTime.value = e.detail.value }

async function saveRecord() {
  if (!sleepTime.value || !wakeTime.value) {
    uni.showToast({ title: '请选择睡眠时间', icon: 'none' })
    return
  }
  const hours = parseFloat(duration.value)
  try {
    await wx.cloud.callFunction({
      name: 'sleep',
      data: {
        action: 'addRecord',
        date: getToday(),
        sleepTime: sleepTime.value,
        wakeTime: wakeTime.value,
        hours,
        quality: quality.value
      }
    })
    uni.showToast({ title: '保存成功', icon: 'success' })
    await loadRecords()
    buildWeekData()
  } catch (e) {
    uni.showToast({ title: '请先部署 sleep 云函数', icon: 'none' })
  }
}

function goBack() { uni.navigateBack() }
</script>

<style lang="scss" scoped>
.sleep-page { @extend %page-container; }
.sleep-header { margin-bottom: 24rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.summary-card {
  @extend %card-glow;
  margin-bottom: $card-gap;
}
.sum-row { display: flex; align-items: center; justify-content: space-around; }
.sum-item { text-align: center; }
.sum-val {
  font-size: 40rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.sum-label { font-size: 20rpx; color: $text-muted; display: block; margin-top: 4rpx; }
.sum-divider { width: 1rpx; height: 48rpx; background: rgba(255, 255, 255, 0.06); }

.chart-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.card-title { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; margin-bottom: 24rpx; }
.week-chart {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  height: 220rpx;
  gap: 12rpx;
}
.wk-bar { flex: 1; display: flex; flex-direction: column; align-items: center; gap: 6rpx; }
.wk-bg {
  width: 100%;
  height: 150rpx;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 8rpx;
  position: relative;
  overflow: hidden;
}
.wk-fill {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: $gradient-accent;
  border-radius: 8rpx;
  transition: height 0.5s ease;
  min-height: 4rpx;
}
.wk-hours { font-size: 18rpx; color: $text-secondary; font-weight: 600; }
.wk-date { font-size: 16rpx; color: $text-muted; }

.add-card {
  @extend %card-glow;
  margin-bottom: $card-gap;
}
.time-row {
  display: flex;
  align-items: center;
  gap: 16rpx;
  margin-bottom: 24rpx;
}
.time-item { flex: 1; }
.time-label { font-size: $font-caption; color: $text-secondary; display: block; margin-bottom: 8rpx; }
.time-picker {
  height: 80rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 16rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}
.time-val { font-size: 36rpx; font-weight: 700; color: $text-primary; }
.time-arrow { font-size: 28rpx; color: $text-muted; margin-top: 32rpx; }

.duration-display {
  text-align: center;
  margin-bottom: 24rpx;
  padding: 16rpx;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 12rpx;
}
.dur-val { font-size: $font-body; color: $accent; font-weight: 600; }

.quality-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24rpx;
}
.quality-label { font-size: $font-body; color: $text-secondary; }
.stars { display: flex; gap: 12rpx; }
.star {
  font-size: 48rpx;
  color: rgba(255, 255, 255, 0.15);
  transition: all 0.2s;
}
.star.active { color: #FFD54F; }

.save-btn {
  width: 100%;
  height: 88rpx;
  background: $gradient-accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 44rpx;
  box-shadow: 0 8rpx 32rpx rgba(255, 255, 255, 0.15);
}
.save-btn:active { transform: scale(0.97); }

.history-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.history-list { display: flex; flex-direction: column; gap: 16rpx; }
.hist-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20rpx;
  background: rgba(255, 255, 255, 0.03);
  border-radius: 12rpx;
}
.hist-date { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; }
.hist-time { font-size: $font-caption; color: $text-muted; display: block; margin-top: 4rpx; }
.hist-right { text-align: right; }
.hist-hours {
  font-size: 32rpx;
  font-weight: 700;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.hist-stars { font-size: 24rpx; color: rgba(255, 255, 255, 0.15); display: block; margin-top: 4rpx; }
.hist-stars .active { color: #FFD54F; }
</style>

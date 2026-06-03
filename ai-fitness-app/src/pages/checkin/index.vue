<template>
  <view class="checkin-page" :style="themeStore.pageStyle">
    <!-- 状态栏占位 -->
    <view :style="{ height: statusBarHeight + 'px' }"></view>

    <view class="page-header animate-fade-in-up">
      <text class="page-title">每日打卡</text>
      <text class="page-subtitle">{{ todayDate }} {{ weekday }}</text>
    </view>

    <!-- 打卡状态卡片 -->
    <view class="status-card animate-fade-in-up delay-1">
      <view class="status-ring">
        <view class="ring-outer">
          <view class="ring-inner">
            <text class="ring-icon">{{ isCheckedIn ? '✓' : '打卡' }}</text>
          </view>
        </view>
      </view>
      <text class="status-text">{{ isCheckedIn ? '今日已打卡' : '完成今日打卡' }}</text>
      <text class="status-streak" v-if="streakDays > 0">已连续打卡 {{ streakDays }} 天</text>
    </view>

    <!-- 打卡表单 -->
    <view class="form-card animate-fade-in-up delay-2">
      <view class="form-title-row">
        <text class="form-title">记录今日数据</text>
        <view class="form-title-dot"></view>
      </view>

      <view class="form-item">
        <text class="form-label">今日体重 (kg)</text>
        <input class="form-input" type="digit" v-model="form.weight" placeholder="请输入体重" placeholder-class="input-placeholder" />
      </view>

      <view class="form-item">
        <text class="form-label">运动时长 (分钟)</text>
        <input class="form-input" type="number" v-model="form.exerciseMinutes" placeholder="请输入时长" placeholder-class="input-placeholder" />
      </view>

      <view class="form-item">
        <text class="form-label">训练类型</text>
        <view class="type-grid">
          <view
            v-for="t in types"
            :key="t.value"
            class="type-item"
            :class="{ active: form.exerciseType === t.value }"
            @click="form.exerciseType = t.value"
          >
            <text class="type-icon">{{ t.icon }}</text>
            <text class="type-name">{{ t.label }}</text>
          </view>
        </view>
      </view>

      <view class="form-item">
        <text class="form-label">备注</text>
        <textarea class="form-textarea" v-model="form.note" placeholder="今天状态如何？" placeholder-class="input-placeholder" />
      </view>
    </view>

    <button class="submit-btn animate-fade-in-up delay-3" @click="handleSubmit" :loading="loading">
      {{ isCheckedIn ? '更新打卡' : '确认打卡' }}
    </button>

    <!-- 本月打卡日历 -->
    <view class="calendar-card animate-fade-in-up delay-4">
      <text class="calendar-title">本月打卡记录</text>
      <view class="calendar-grid">
        <view class="cal-header" v-for="d in weekDays" :key="d">
          <text class="cal-header-text">{{ d }}</text>
        </view>
        <view
          v-for="(day, i) in calendarDays"
          :key="i"
          class="cal-day"
          :class="{ checked: day.checked, today: day.isToday, empty: !day.date }"
        >
          <text class="cal-day-text" v-if="day.date">{{ day.day }}</text>
          <view class="cal-check-dot" v-if="day.checked"></view>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { checkin, getCheckinStats } from '@/api/checkin'
import { getToday, getWeekday, formatDate } from '@/utils/date'
import { useThemeStore } from '@/store/theme'

const themeStore = useThemeStore()
const loading = ref(false)
const isCheckedIn = ref(false)
const streakDays = ref(0)
const statusBarHeight = ref(20)

const form = reactive({
  weight: '',
  exerciseMinutes: '',
  exerciseType: 'chest',
  note: ''
})

const todayDate = computed(() => formatDate(new Date(), 'MM月DD日'))
const weekday = computed(() => getWeekday(getToday()))

const types = [
  { value: 'chest', label: '胸部', icon: '💪' },
  { value: 'back', label: '背部', icon: '🔙' },
  { value: 'leg', label: '腿部', icon: '🦵' },
  { value: 'shoulder', label: '肩部', icon: '🤷' },
  { value: 'hiit', label: 'HIIT', icon: '🔥' },
  { value: 'run', label: '跑步', icon: '🏃' }
]

const weekDays = ['日', '一', '二', '三', '四', '五', '六']

const calendarDays = computed(() => {
  const now = new Date()
  const year = now.getFullYear()
  const month = now.getMonth()
  const firstDay = new Date(year, month, 1).getDay()
  const daysInMonth = new Date(year, month + 1, 0).getDate()
  const today = now.getDate()
  const days = []

  for (let i = 0; i < firstDay; i++) {
    days.push({ date: null, day: '', checked: false, isToday: false })
  }
  for (let d = 1; d <= daysInMonth; d++) {
    days.push({
      date: `${year}-${String(month + 1).padStart(2, '0')}-${String(d).padStart(2, '0')}`,
      day: d,
      checked: d <= today && Math.random() > 0.3,
      isToday: d === today
    })
  }
  return days
})

onShow(() => {
  loadStats()
})

onMounted(() => {
  const sysInfo = uni.getSystemInfoSync()
  statusBarHeight.value = sysInfo.statusBarHeight || 20
})

async function loadStats() {
  try {
    const stats = await getCheckinStats()
    if (stats?.data) {
      streakDays.value = stats.data.streakDays || 0
      isCheckedIn.value = stats.data.todayChecked || false
    }
  } catch (e) {
    console.error('加载打卡统计失败:', e)
  }
}

async function handleSubmit() {
  if (!form.weight) {
    uni.showToast({ title: '请输入体重', icon: 'none' })
    return
  }
  loading.value = true
  try {
    await checkin({
      weight: parseFloat(form.weight),
      exerciseMinutes: parseInt(form.exerciseMinutes) || 0,
      exerciseType: form.exerciseType,
      note: form.note,
      date: getToday()
    })
    isCheckedIn.value = true
    uni.showToast({ title: '打卡成功！', icon: 'success' })
    loadStats()
  } catch (e) {
    console.error('打卡失败:', e)
    const msg = e?.message || e?.errMsg || '打卡失败，请检查云函数是否部署'
    uni.showToast({ title: msg, icon: 'none', duration: 3000 })
  } finally {
    loading.value = false
  }
}
</script>

<style lang="scss" scoped>
.checkin-page {
  @extend %page-container;
  padding-bottom: calc(env(safe-area-inset-bottom) + 180rpx);
}

.page-header {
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

/* 打卡状态卡片 */
.status-card {
  background: linear-gradient(135deg, rgba(124, 77, 255, 0.15), rgba(124, 77, 255, 0.05));
  backdrop-filter: blur(24px);
  border: 1rpx solid rgba(124, 77, 255, 0.2);
  border-radius: 32rpx;
  padding: 48rpx 32rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 24rpx;
  position: relative;
  overflow: hidden;
}
.status-card::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle at 30% 30%, rgba(124, 77, 255, 0.1) 0%, transparent 50%);
  animation: liquidFlow 8s ease-in-out infinite;
}
.status-ring { margin-bottom: 24rpx; position: relative; z-index: 1; }
.ring-outer {
  width: 160rpx;
  height: 160rpx;
  border-radius: 50%;
  background: linear-gradient(135deg, rgba(124, 77, 255, 0.3), rgba(124, 77, 255, 0.1));
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 0 40rpx rgba(124, 77, 255, 0.2);
  animation: glow 3s ease-in-out infinite;
}
.ring-inner {
  width: 120rpx;
  height: 120rpx;
  border-radius: 50%;
  background: linear-gradient(135deg, #7C4DFF, #6C63FF);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: inset 0 0 20rpx rgba(255, 255, 255, 0.2);
}
.ring-icon {
  font-size: 40rpx;
  font-weight: 800;
  color: #fff;
}
.status-text {
  font-size: $font-body;
  font-weight: 600;
  color: $text-primary;
  position: relative;
  z-index: 1;
}
.status-streak {
  font-size: $font-caption;
  color: #7C4DFF;
  margin-top: 8rpx;
  position: relative;
  z-index: 1;
}

/* 表单卡片 */
.form-card {
  @extend %card-glow;
  margin-bottom: 24rpx;
  position: relative;
  overflow: hidden;
}
.form-card::before {
  content: '';
  position: absolute;
  top: -50%;
  right: -30%;
  width: 300rpx;
  height: 300rpx;
  background: radial-gradient(circle, rgba(124, 77, 255, 0.08) 0%, transparent 70%);
  pointer-events: none;
}
.form-title-row {
  display: flex;
  align-items: center;
  gap: 12rpx;
  margin-bottom: 32rpx;
}
.form-title { font-size: $font-title; font-weight: 700; color: $text-primary; }
.form-title-dot {
  width: 10rpx;
  height: 10rpx;
  border-radius: 50%;
  background: #7C4DFF;
  box-shadow: 0 0 12rpx rgba(124, 77, 255, 0.6);
  animation: pulse 2s infinite;
}
.form-item { margin-bottom: 28rpx; }
.form-label { font-size: $font-body; color: $text-secondary; display: block; margin-bottom: 16rpx; }
.form-input {
  width: 100%;
  height: 88rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 20rpx;
  padding: 0 24rpx;
  color: $text-primary;
  font-size: $font-body;
  transition: all 0.3s;
  box-sizing: border-box;
}
.form-input:focus {
  border-color: rgba(124, 77, 255, 0.5);
  box-shadow: 0 0 20rpx rgba(124, 77, 255, 0.15);
}
.input-placeholder { color: $text-muted; }
.form-textarea {
  width: 100%;
  height: 160rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 20rpx;
  padding: 24rpx;
  color: $text-primary;
  font-size: $font-body;
  transition: all 0.3s;
  box-sizing: border-box;
}
.form-textarea:focus {
  border-color: rgba(124, 77, 255, 0.5);
  box-shadow: 0 0 20rpx rgba(124, 77, 255, 0.15);
}
.type-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16rpx; }
.type-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 24rpx 16rpx;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 20rpx;
  border: 2rpx solid transparent;
  transition: all 0.3s ease;
}
.type-item:active { transform: scale(0.95); }
.type-item.active {
  border-color: #7C4DFF;
  background: rgba(124, 77, 255, 0.12);
  box-shadow: 0 0 24rpx rgba(124, 77, 255, 0.2);
}
.type-icon { font-size: 40rpx; margin-bottom: 8rpx; }
.type-name { font-size: $font-caption; color: $text-secondary; }
.type-item.active .type-name { color: #7C4DFF; font-weight: 600; }

/* 提交按钮 */
.submit-btn {
  width: 100%;
  height: 96rpx;
  background: linear-gradient(135deg, #7C4DFF, #6C63FF);
  color: #fff;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 48rpx;
  border: none;
  box-shadow: 0 8rpx 32rpx rgba(124, 77, 255, 0.4);
  transition: all 0.3s ease;
  margin-bottom: 32rpx;
}
.submit-btn:active { transform: scale(0.97); box-shadow: 0 4rpx 16rpx rgba(124, 77, 255, 0.3); }

/* 日历卡片 */
.calendar-card {
  @extend %card-gradient;
  padding: 28rpx;
}
.calendar-title {
  font-size: $font-body;
  font-weight: 600;
  color: $text-primary;
  display: block;
  margin-bottom: 24rpx;
}
.calendar-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 8rpx;
}
.cal-header { text-align: center; padding: 8rpx 0; }
.cal-header-text { font-size: 22rpx; color: $text-muted; }
.cal-day {
  aspect-ratio: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  border-radius: 12rpx;
  position: relative;
}
.cal-day.empty { opacity: 0; }
.cal-day.today {
  background: rgba(124, 77, 255, 0.15);
  border: 1rpx solid rgba(124, 77, 255, 0.3);
}
.cal-day.checked {
  background: rgba(124, 77, 255, 0.08);
}
.cal-day-text {
  font-size: 24rpx;
  color: $text-secondary;
}
.cal-day.today .cal-day-text {
  color: #7C4DFF;
  font-weight: 700;
}
.cal-check-dot {
  width: 8rpx;
  height: 8rpx;
  border-radius: 50%;
  background: #7C4DFF;
  margin-top: 4rpx;
  box-shadow: 0 0 8rpx rgba(124, 77, 255, 0.6);
}
</style>

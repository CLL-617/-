<template>
  <view class="history-page" :style="themeStore.pageStyle">
    <view class="stats-row animate-fade-in-up">
      <view class="stat-box">
        <text class="stat-num">{{ stats.streak }}</text>
        <text class="stat-desc">连续打卡</text>
        <view class="stat-glow streak-glow"></view>
      </view>
      <view class="stat-box">
        <text class="stat-num">{{ stats.monthDays }}</text>
        <text class="stat-desc">本月打卡</text>
        <view class="stat-glow month-glow"></view>
      </view>
    </view>

    <view class="animate-fade-in-up delay-1">
      <CheckinCalendar :checkedDates="checkedDates" />
    </view>

    <view class="record-title animate-fade-in-up delay-2">打卡记录</view>
    <view v-if="records.length === 0" class="empty-text animate-fade-in-up delay-2">暂无打卡记录</view>
    <view class="record-card animate-fade-in-up" v-for="(r, i) in records" :key="r._id" :style="{ animationDelay: (i * 0.06 + 0.3) + 's' }">
      <view class="record-header">
        <text class="record-date">{{ r.date }}</text>
        <text class="record-type">{{ typeMap[r.exerciseType] || r.exerciseType }}</text>
      </view>
      <view class="record-body">
        <view class="record-item">
          <text class="record-label">体重</text>
          <text class="record-value">{{ r.weight }}kg</text>
        </view>
        <view class="record-item">
          <text class="record-label">运动时长</text>
          <text class="record-value">{{ r.exerciseMinutes }}分钟</text>
        </view>
      </view>
      <text v-if="r.note" class="record-note">{{ r.note }}</text>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useThemeStore } from '@/store/theme'
import { getCheckinHistory, getCheckinStats } from '@/api/checkin'
import { formatDate } from '@/utils/date'
import CheckinCalendar from '@/components/CheckinCalendar.vue'

const themeStore = useThemeStore()

const stats = ref({ streak: 0, monthDays: 0 })
const checkedDates = ref([])
const records = ref([])

const typeMap = {
  chest: '胸部训练',
  back: '背部训练',
  leg: '腿部训练',
  shoulder: '肩部训练',
  hiit: 'HIIT燃脂'
}

onMounted(async () => {
  const statsRes = await getCheckinStats()
  if (statsRes?.data) stats.value = statsRes.data

  const month = formatDate(new Date(), 'YYYY-MM')
  const historyRes = await getCheckinHistory(month)
  if (historyRes?.data) {
    records.value = historyRes.data
    checkedDates.value = historyRes.data.map(c => c.date)
  }
})
</script>

<style lang="scss" scoped>
.history-page { @extend %page-container; }
.stats-row { display: flex; gap: $card-gap; margin-bottom: $card-gap; }
.stat-box {
  @extend %card-glow;
  flex: 1;
  text-align: center;
  position: relative;
  overflow: hidden;
}
.stat-glow {
  position: absolute;
  width: 120rpx;
  height: 120rpx;
  border-radius: 50%;
  pointer-events: none;
}
.streak-glow {
  bottom: -30rpx;
  left: -20rpx;
  background: radial-gradient(circle, rgba(255, 112, 67, 0.12) 0%, transparent 70%);
}
.month-glow {
  bottom: -30rpx;
  right: -20rpx;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.12) 0%, transparent 70%);
}
.stat-num {
  font-size: 56rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.stat-desc { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 8rpx; }
.record-title { font-size: $font-body; font-weight: 600; color: $text-primary; margin: 32rpx 0 16rpx; }
.empty-text { font-size: $font-caption; color: $text-muted; text-align: center; padding: 48rpx 0; }
.record-card {
  @extend %card-gradient;
  margin-bottom: 16rpx;
  transition: all 0.3s ease;
}
.record-card:active { transform: scale(0.98); }
.record-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16rpx; }
.record-date { font-size: $font-body; font-weight: 600; color: $text-primary; }
.record-type {
  font-size: $font-caption;
  color: $accent;
  background: rgba(255, 255, 255, 0.1);
  padding: 6rpx 20rpx;
  border-radius: 8rpx;
  font-weight: 500;
}
.record-body { display: flex; gap: 48rpx; }
.record-label { font-size: $font-caption; color: $text-secondary; display: block; }
.record-value { font-size: $font-body; color: $text-primary; font-weight: 600; display: block; margin-top: 4rpx; }
.record-note { font-size: $font-caption; color: $text-muted; margin-top: 16rpx; display: block; }
</style>

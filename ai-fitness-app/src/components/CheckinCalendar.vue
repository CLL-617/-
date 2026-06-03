<template>
  <view class="calendar">
    <view class="calendar-header">
      <text class="cal-nav" @click="prevMonth">◀</text>
      <text class="cal-title">{{ year }}年{{ month }}月</text>
      <text class="cal-nav" @click="nextMonth">▶</text>
    </view>
    <view class="calendar-weeks">
      <text class="cal-week" v-for="d in weekDays" :key="d">{{ d }}</text>
    </view>
    <view class="calendar-days">
      <view class="cal-day" v-for="(d, i) in days" :key="i" :class="{ checked: d.checked, today: d.today, empty: !d.day }">
        <text v-if="d.day">{{ d.day }}</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'
import { getMonthDays } from '@/utils/date'

const props = defineProps({
  checkedDates: { type: Array, default: () => [] }
})

const weekDays = ['一', '二', '三', '四', '五', '六', '日']
const now = new Date()
const year = ref(now.getFullYear())
const month = ref(now.getMonth() + 1)

const days = computed(() => {
  const total = getMonthDays(year.value, month.value)
  const firstDay = new Date(year.value, month.value - 1, 1).getDay()
  const offset = firstDay === 0 ? 6 : firstDay - 1
  const result = []
  const todayStr = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')}`
  for (let i = 0; i < offset; i++) result.push({ day: 0 })
  for (let d = 1; d <= total; d++) {
    const dateStr = `${year.value}-${String(month.value).padStart(2, '0')}-${String(d).padStart(2, '0')}`
    result.push({ day: d, checked: props.checkedDates.includes(dateStr), today: dateStr === todayStr })
  }
  return result
})

function prevMonth() {
  if (month.value === 1) { year.value--; month.value = 12 }
  else month.value--
}
function nextMonth() {
  if (month.value === 12) { year.value++; month.value = 1 }
  else month.value++
}
</script>

<style lang="scss" scoped>
.calendar {
  @extend %card-gradient;
  position: relative;
  overflow: hidden;
}
.calendar::before {
  content: '';
  position: absolute;
  top: -40rpx;
  right: -40rpx;
  width: 200rpx;
  height: 200rpx;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.06) 0%, transparent 70%);
  pointer-events: none;
}
.calendar-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24rpx; }
.cal-nav {
  font-size: 32rpx;
  color: $accent;
  padding: 8rpx 16rpx;
  transition: opacity 0.2s;
}
.cal-nav:active { opacity: 0.6; }
.cal-title { font-size: $font-body; font-weight: 600; color: $text-primary; }
.calendar-weeks { display: grid; grid-template-columns: repeat(7, 1fr); margin-bottom: 16rpx; }
.cal-week { text-align: center; font-size: $font-caption; color: $text-muted; }
.calendar-days { display: grid; grid-template-columns: repeat(7, 1fr); gap: 8rpx; }
.cal-day {
  aspect-ratio: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  font-size: $font-caption;
  color: $text-secondary;
  transition: all 0.2s ease;
}
.cal-day.checked {
  background: $gradient-accent;
  color: $bg-primary;
  font-weight: 700;
  box-shadow: 0 4rpx 12rpx rgba(255, 255, 255, 0.3);
}
.cal-day.today {
  border: 2rpx solid $accent;
  box-shadow: 0 0 12rpx rgba(255, 255, 255, 0.2);
}
.cal-day.empty { visibility: hidden; }
</style>

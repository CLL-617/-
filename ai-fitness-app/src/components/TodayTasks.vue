<template>
  <view class="tasks-card animate-fade-in-up">
    <view class="tasks-header">
      <text class="tasks-title">今日任务</text>
      <text class="tasks-date">{{ todayStr }}</text>
    </view>

    <!-- Water -->
    <view class="task-item" @click="$emit('goWater')">
      <view class="task-icon-wrap water-bg">
        <text class="task-icon">💧</text>
      </view>
      <view class="task-info">
        <view class="task-top">
          <text class="task-name">饮水</text>
          <text class="task-value">{{ waterAmount }} / {{ waterTarget }}ml</text>
        </view>
        <view class="task-bar-track">
          <view class="task-bar-fill water-fill" :style="{ width: waterPercent + '%' }"></view>
        </view>
      </view>
      <text class="task-arrow">></text>
    </view>

    <!-- Calories -->
    <view class="task-item" @click="$emit('goDiet')">
      <view class="task-icon-wrap cal-bg">
        <text class="task-icon">🔥</text>
      </view>
      <view class="task-info">
        <view class="task-top">
          <text class="task-name">热量</text>
          <text class="task-value">{{ calories }} / {{ calTarget }}kcal</text>
        </view>
        <view class="task-bar-track">
          <view class="task-bar-fill cal-fill" :style="{ width: calPercent + '%' }"></view>
        </view>
      </view>
      <text class="task-arrow">></text>
    </view>

    <!-- Training -->
    <view class="task-item" @click="$emit('goTraining')">
      <view class="task-icon-wrap train-bg">
        <text class="task-icon">🏋️</text>
      </view>
      <view class="task-info">
        <view class="task-top">
          <text class="task-name">训练</text>
          <text class="task-value">{{ trained ? '已完成 ' + trained + ' 分钟' : '还没开始哦' }}</text>
        </view>
        <view class="task-bar-track">
          <view class="task-bar-fill train-fill" :style="{ width: trainPercent + '%' }"></view>
        </view>
      </view>
      <text class="task-arrow">></text>
    </view>

    <!-- Checkin -->
    <view class="task-item" @click="$emit('goCheckin')">
      <view class="task-icon-wrap check-bg">
        <text class="task-icon">✅</text>
      </view>
      <view class="task-info">
        <view class="task-top">
          <text class="task-name">打卡</text>
          <text class="task-value">{{ checkedIn ? '已打卡' : '还没打卡' }}</text>
        </view>
      </view>
      <text class="task-arrow">></text>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getWater } from '@/api/diet'
import { getCheckinStats } from '@/api/checkin'
import { getToday, formatDate } from '@/utils/date'

const props = defineProps({
  calories: { type: Number, default: 0 },
  calTarget: { type: Number, default: 2000 }
})

defineEmits(['goWater', 'goDiet', 'goTraining', 'goCheckin'])

const todayStr = formatDate(new Date(), 'MM月DD日')
const waterAmount = ref(0)
const waterTarget = ref(2000)
const trained = ref(0)
const checkedIn = ref(false)

const waterPercent = ref(0)
const calPercent = ref(0)
const trainPercent = ref(0)

onMounted(() => loadTasks())

async function loadTasks() {
  try {
    const waterRes = await getWater(getToday())
    if (waterRes?.data) {
      waterAmount.value = waterRes.data.amount || 0
      waterTarget.value = waterRes.data.target || 2000
      waterPercent.value = Math.min(Math.round((waterAmount.value / waterTarget.value) * 100), 100)
    }
  } catch (e) {}

  try {
    const statsRes = await getCheckinStats()
    if (statsRes?.data) {
      trained.value = statsRes.data.todayExercise || 0
      checkedIn.value = statsRes.data.todayCheckedIn || false
      trainPercent.value = Math.min(Math.round((trained.value / 30) * 100), 100)
    }
  } catch (e) {}
}

// Watch calories prop
import { watch } from 'vue'
watch(() => props.calories, (val) => {
  calPercent.value = Math.min(Math.round((val / props.calTarget) * 100), 100)
}, { immediate: true })
</script>

<style lang="scss" scoped>
.tasks-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.tasks-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}
.tasks-title { font-size: $font-body; font-weight: 600; color: $text-primary; }
.tasks-date { font-size: 22rpx; color: $text-muted; }

.task-item {
  display: flex;
  align-items: center;
  padding: 16rpx 0;
  border-top: 1rpx solid var(--divider, rgba(255,255,255,0.04));
  transition: background 0.2s;
}
.task-item:active { background: var(--accent-dim, rgba(255,255,255,0.03)); }
.task-icon-wrap {
  width: 64rpx;
  height: 64rpx;
  border-radius: 16rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 16rpx;
  flex-shrink: 0;
}
.water-bg { background: rgba(66, 165, 245, 0.12); }
.cal-bg { background: rgba(255, 112, 67, 0.12); }
.train-bg { background: rgba(255, 255, 255, 0.08); }
.check-bg { background: rgba(76, 175, 80, 0.12); }
.task-icon { font-size: 32rpx; }
.task-info { flex: 1; }
.task-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8rpx;
}
.task-name { font-size: $font-caption; color: $text-primary; font-weight: 600; }
.task-value { font-size: 22rpx; color: $text-muted; }
.task-bar-track {
  height: 8rpx;
  background: var(--accent-dim, rgba(255,255,255,0.06));
  border-radius: 4rpx;
  overflow: hidden;
}
.task-bar-fill {
  height: 100%;
  border-radius: 4rpx;
  transition: width 0.5s ease;
}
.water-fill { background: linear-gradient(90deg, #42A5F5, #64B5F6); }
.cal-fill { background: linear-gradient(90deg, #FF7043, #FF8A65); }
.train-fill { background: $gradient-accent; }
.task-arrow { font-size: $font-caption; color: $text-muted; margin-left: 12rpx; }
</style>

<template>
  <view class="home-page" :style="themeStore.pageStyle">
    <!-- 状态栏占位 -->
    <view :style="{ height: statusBarHeight + 'px' }"></view>

    <view class="home-header animate-fade-in-up">
      <view class="header-info">
        <text class="greeting">{{ greeting }}，{{ userName }}</text>
        <text class="date-text">{{ todayDate }} {{ weekday }}</text>
      </view>
      <view class="header-dot" @click="goMine">
        <view class="dot-avatar">{{ userName.charAt(0) }}</view>
      </view>
    </view>

    <!-- 今日任务 -->
    <TodayTasks
      class="animate-fade-in-up delay-1"
      :calories="dietStore.dailySummary.calories"
      :calTarget="dietStore.targets.calories"
      @goWater="goWater"
      @goDiet="goDiet"
      @goTraining="goTraining"
      @goCheckin="goCheckin"
    />

    <!-- 体重趋势 -->
    <WeightTrend class="animate-fade-in-up delay-3" @click="goBodyStats" />

    <!-- 数据卡片 -->
    <view class="stat-row animate-fade-in-up delay-4">
      <StatCard icon="🔥" :value="todayExercise" label="运动(分钟)" color="#7C4DFF" />
      <StatCard icon="📅" :value="checkinDays" label="打卡天数" color="#B388FF" @click="goHistory" />
    </view>

    <!-- 快捷入口 -->
    <view class="quick-row animate-fade-in-up delay-5">
      <view class="quick-btn" @click="goMine">
        <view class="quick-icon-wrap mine-icon">
          <text class="quick-icon">👤</text>
        </view>
        <text class="quick-text">我的</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { useUserStore } from '@/store/user'
import { useDietStore } from '@/store/diet'
import { useThemeStore } from '@/store/theme'
import { getCheckinStats } from '@/api/checkin'
import { getGreeting, getToday, getWeekday, formatDate } from '@/utils/date'
import StatCard from '@/components/StatCard.vue'
import TodayTasks from '@/components/TodayTasks.vue'
import WeightTrend from '@/components/WeightTrend.vue'

const userStore = useUserStore()
const dietStore = useDietStore()
const themeStore = useThemeStore()

const checkinDays = ref(0)
const todayExercise = ref(0)
const statusBarHeight = ref(20)

const greeting = computed(() => getGreeting())
const userName = computed(() => userStore.userInfo?.nickName || '健身达人')
const todayDate = computed(() => formatDate(new Date(), 'MM月DD日'))
const weekday = computed(() => getWeekday(getToday()))

onMounted(() => {
  const sysInfo = uni.getSystemInfoSync()
  statusBarHeight.value = sysInfo.statusBarHeight || 20
})

onShow(() => {
  loadData()
})

async function loadData() {
  await userStore.fetchProfile()
  await dietStore.fetchRecords()
  await dietStore.fetchSummary()
  try {
    const stats = await getCheckinStats()
    if (stats?.data) {
      checkinDays.value = stats.data.totalDays || 0
      todayExercise.value = stats.data.todayExercise || 0
    }
  } catch (e) {
    console.error('加载打卡统计失败:', e)
  }
}

function goDiet() { uni.switchTab({ url: '/pages/diet/index' }) }
function goTraining() { uni.switchTab({ url: '/pages/training/index' }) }
function goCheckin() { uni.switchTab({ url: '/pages/checkin/index' }) }
function goHistory() { uni.navigateTo({ url: '/pages/mine/history' }) }
function goMine() { uni.switchTab({ url: '/pages/mine/index' }) }
function goWater() { uni.navigateTo({ url: '/pages/diet/water' }) }
function goBodyStats() { uni.navigateTo({ url: '/pages/mine/body-stats' }) }
</script>

<style lang="scss" scoped>
.home-page {
  @extend %page-container;
  padding-bottom: calc(env(safe-area-inset-bottom) + 180rpx);
}

.home-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 32rpx 0 16rpx;
}
.greeting {
  font-size: 48rpx;
  font-weight: 800;
  color: $text-primary;
  display: block;
  letter-spacing: 2rpx;
}
.date-text {
  font-size: $font-caption;
  color: $text-secondary;
  display: block;
  margin-top: 8rpx;
}
.header-dot { padding: 8rpx; }
.dot-avatar {
  width: 72rpx;
  height: 72rpx;
  border-radius: 50%;
  background: linear-gradient(135deg, #7C4DFF, #6C63FF);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28rpx;
  font-weight: 700;
  color: #fff;
  box-shadow: 0 0 24rpx rgba(124, 77, 255, 0.3);
}

.stat-row {
  display: flex;
  gap: $card-gap;
  margin-bottom: $card-gap;
}
.stat-row > view { flex: 1; }

.quick-row {
  display: flex;
  gap: $card-gap;
}
.quick-btn {
  @extend %card-gradient;
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16rpx;
  transition: all 0.3s ease;
}
.quick-btn:active {
  transform: scale(0.95);
}
.quick-icon-wrap {
  width: 88rpx;
  height: 88rpx;
  border-radius: 24rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}
.mine-icon { background: rgba(124, 77, 255, 0.15); }
.quick-icon { font-size: 44rpx; }
.quick-text { font-size: $font-caption; color: $text-primary; font-weight: 600; }
</style>

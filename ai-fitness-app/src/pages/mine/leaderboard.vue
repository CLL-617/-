<template>
  <view class="lb-page" :style="themeStore.pageStyle">
    <view class="lb-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">运动排行榜</text>
      </view>
    </view>

    <!-- Period Tabs -->
    <view class="period-tabs animate-fade-in-up delay-1">
      <view
        class="period-tab"
        :class="{ active: currentPeriod === p.value }"
        v-for="p in periods"
        :key="p.value"
        @click="switchPeriod(p.value)"
      >
        <text class="period-text">{{ p.label }}</text>
      </view>
    </view>

    <!-- Loading -->
    <view class="loading-wrap" v-if="loading">
      <text class="loading-text">加载中...</text>
    </view>

    <!-- Empty -->
    <view class="empty-wrap" v-else-if="leaderboard.length === 0">
      <text class="empty-icon">🏆</text>
      <text class="empty-text">暂无数据，快去运动吧！</text>
    </view>

    <!-- Podium Top 3 -->
    <view class="podium animate-fade-in-up delay-2" v-else-if="leaderboard.length >= 3">
      <!-- 2nd Place -->
      <view class="podium-item second" @click="showDetail(leaderboard[1])">
        <view class="podium-avatar-wrap">
          <image class="podium-avatar" :src="leaderboard[1].avatarUrl || '/static/images/default-avatar.png'" />
          <view class="podium-badge silver">2</view>
        </view>
        <text class="podium-name">{{ leaderboard[1].nickName }}</text>
        <text class="podium-stat">{{ leaderboard[1].totalDuration }}分钟</text>
        <view class="podium-bar silver-bar"></view>
      </view>
      <!-- 1st Place -->
      <view class="podium-item first" @click="showDetail(leaderboard[0])">
        <view class="podium-crown">👑</view>
        <view class="podium-avatar-wrap">
          <image class="podium-avatar" :src="leaderboard[0].avatarUrl || '/static/images/default-avatar.png'" />
          <view class="podium-badge gold">1</view>
        </view>
        <text class="podium-name">{{ leaderboard[0].nickName }}</text>
        <text class="podium-stat">{{ leaderboard[0].totalDuration }}分钟</text>
        <view class="podium-bar gold-bar"></view>
      </view>
      <!-- 3rd Place -->
      <view class="podium-item third" @click="showDetail(leaderboard[2])">
        <view class="podium-avatar-wrap">
          <image class="podium-avatar" :src="leaderboard[2].avatarUrl || '/static/images/default-avatar.png'" />
          <view class="podium-badge bronze">3</view>
        </view>
        <text class="podium-name">{{ leaderboard[2].nickName }}</text>
        <text class="podium-stat">{{ leaderboard[2].totalDuration }}分钟</text>
        <view class="podium-bar bronze-bar"></view>
      </view>
    </view>

    <!-- Rest of List -->
    <view class="rank-list animate-fade-in-up delay-3">
      <view
        class="rank-item"
        :class="{ 'is-me': r.isMe }"
        v-for="r in restList"
        :key="r.userId"
      >
        <text class="rank-num">{{ r.rank }}</text>
        <image class="rank-avatar" :src="r.avatarUrl || '/static/images/default-avatar.png'" />
        <view class="rank-info">
          <text class="rank-name">{{ r.nickName }}</text>
          <text class="rank-detail">{{ r.totalWorkouts }}次训练 · {{ r.totalExercises }}个动作</text>
        </view>
        <view class="rank-duration">
          <text class="rank-dur-num">{{ r.totalDuration }}</text>
          <text class="rank-dur-unit">分钟</text>
        </view>
      </view>
    </view>

    <!-- My Rank Footer -->
    <view class="my-rank-bar animate-fade-in-up delay-4" v-if="myRank">
      <text class="my-rank-pos">#{{ myRank.rank }}</text>
      <image class="my-rank-avatar" :src="myRank.avatarUrl || '/static/images/default-avatar.png'" />
      <view class="my-rank-info">
        <text class="my-rank-name">{{ myRank.nickName }}</text>
        <text class="my-rank-stat">{{ myRank.totalWorkouts }}次 · {{ myRank.totalDuration }}分钟</text>
      </view>
      <view class="my-rank-badge">
        <text class="my-rank-badge-text">我的排名</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useThemeStore } from '@/store/theme'
import { getLeaderboard } from '@/api/leaderboard'

const themeStore = useThemeStore()

const periods = [
  { value: 'week', label: '本周' },
  { value: 'month', label: '本月' },
  { value: 'all', label: '总榜' }
]
const currentPeriod = ref('week')
const leaderboard = ref([])
const myRank = ref(null)
const loading = ref(false)

const restList = computed(() => leaderboard.value.slice(3))

onMounted(() => loadRank())

async function loadRank() {
  loading.value = true
  try {
    const res = await getLeaderboard(currentPeriod.value)
    if (res?.data) {
      leaderboard.value = res.data.leaderboard || []
      myRank.value = res.data.myRank || null
    }
  } catch (e) {
    console.error('加载排行榜失败:', e)
  } finally {
    loading.value = false
  }
}

function switchPeriod(period) {
  currentPeriod.value = period
  loadRank()
}

function showDetail(user) {
  uni.showModal({
    title: user.nickName,
    content: `训练 ${user.totalWorkouts} 次\n总时长 ${user.totalDuration} 分钟\n完成 ${user.totalExercises} 个动作`,
    showCancel: false
  })
}

function goBack() { uni.navigateBack() }
</script>

<style lang="scss" scoped>
.lb-page { @extend %page-container; padding-bottom: 160rpx; }
.lb-header { margin-bottom: 24rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.period-tabs {
  display: flex;
  gap: 16rpx;
  margin-bottom: 32rpx;
}
.period-tab {
  flex: 1;
  text-align: center;
  padding: 20rpx 0;
  border-radius: 40rpx;
  background: var(--accent-dim, rgba(255,255,255,0.06));
  border: 1rpx solid var(--card-border, rgba(255,255,255,0.06));
  transition: all 0.3s ease;
}
.period-tab:active { transform: scale(0.95); }
.period-tab.active {
  background: $gradient-accent;
  border-color: transparent;
}
.period-tab.active .period-text { color: #0A0C14; font-weight: 700; }
.period-text { font-size: $font-body; color: $text-secondary; }

.loading-wrap, .empty-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 120rpx 0;
}
.loading-text { font-size: $font-body; color: $text-muted; }
.empty-icon { font-size: 80rpx; margin-bottom: 16rpx; }
.empty-text { font-size: $font-body; color: $text-muted; }

.podium {
  display: flex;
  justify-content: center;
  align-items: flex-end;
  gap: 16rpx;
  margin-bottom: 32rpx;
  padding: 0 16rpx;
}
.podium-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  flex: 1;
  transition: transform 0.2s;
}
.podium-item:active { transform: scale(0.95); }
.podium-item.first { order: 2; }
.podium-item.second { order: 1; }
.podium-item.third { order: 3; }

.podium-crown { font-size: 40rpx; margin-bottom: 4rpx; }
.podium-avatar-wrap {
  position: relative;
  margin-bottom: 8rpx;
}
.podium-avatar {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50%;
  border: 3rpx solid rgba(255,255,255,0.15);
}
.podium-item.first .podium-avatar {
  width: 120rpx;
  height: 120rpx;
  border-color: #FFD700;
}
.podium-badge {
  position: absolute;
  bottom: -6rpx;
  right: -6rpx;
  width: 36rpx;
  height: 36rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20rpx;
  font-weight: 700;
  color: #FFF;
}
.gold { background: linear-gradient(135deg, #FFD700, #FFA000); }
.silver { background: linear-gradient(135deg, #C0C0C0, #9E9E9E); }
.bronze { background: linear-gradient(135deg, #CD7F32, #A0522D); }
.podium-name {
  font-size: $font-caption;
  color: $text-primary;
  font-weight: 600;
  max-width: 160rpx;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.podium-stat {
  font-size: 22rpx;
  color: $accent;
  font-weight: 700;
  margin-top: 4rpx;
}
.podium-bar {
  width: 100%;
  border-radius: 12rpx 12rpx 0 0;
  margin-top: 12rpx;
}
.gold-bar { height: 120rpx; background: linear-gradient(to top, rgba(255,215,0,0.15), rgba(255,215,0,0.05)); }
.silver-bar { height: 90rpx; background: linear-gradient(to top, rgba(192,192,192,0.15), rgba(192,192,192,0.05)); }
.bronze-bar { height: 70rpx; background: linear-gradient(to top, rgba(205,127,50,0.15), rgba(205,127,50,0.05)); }

.rank-list {
  @extend %card-gradient;
  padding: 0;
  overflow: hidden;
}
.rank-item {
  display: flex;
  align-items: center;
  padding: 24rpx 28rpx;
  border-bottom: 1rpx solid var(--divider, rgba(255,255,255,0.04));
  transition: background 0.2s;
}
.rank-item:last-child { border-bottom: none; }
.rank-item.is-me { background: var(--accent-dim, rgba(255,255,255,0.06)); }
.rank-num {
  width: 56rpx;
  font-size: 32rpx;
  font-weight: 800;
  color: $text-muted;
  text-align: center;
}
.rank-avatar {
  width: 72rpx;
  height: 72rpx;
  border-radius: 50%;
  margin: 0 20rpx;
  border: 2rpx solid var(--card-border, rgba(255,255,255,0.1));
}
.rank-info { flex: 1; }
.rank-name { font-size: $font-body; color: $text-primary; font-weight: 600; display: block; }
.rank-detail { font-size: 22rpx; color: $text-muted; display: block; margin-top: 4rpx; }
.rank-duration { text-align: right; }
.rank-dur-num {
  font-size: 36rpx;
  font-weight: 800;
  color: $accent;
  display: block;
}
.rank-dur-unit { font-size: 20rpx; color: $text-muted; display: block; }

.my-rank-bar {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  align-items: center;
  padding: 20rpx 32rpx;
  padding-bottom: calc(20rpx + env(safe-area-inset-bottom));
  background: linear-gradient(to top, $bg-primary 60%, transparent);
  backdrop-filter: blur(20px);
  border-top: 1rpx solid var(--card-border, rgba(255,255,255,0.08));
}
.my-rank-pos {
  font-size: 36rpx;
  font-weight: 800;
  color: $accent;
  width: 80rpx;
}
.my-rank-avatar {
  width: 64rpx;
  height: 64rpx;
  border-radius: 50%;
  margin-right: 16rpx;
  border: 2rpx solid var(--card-border, rgba(255,255,255,0.1));
}
.my-rank-info { flex: 1; }
.my-rank-name { font-size: $font-body; color: $text-primary; font-weight: 600; display: block; }
.my-rank-stat { font-size: 22rpx; color: $text-muted; display: block; margin-top: 2rpx; }
.my-rank-badge {
  padding: 10rpx 24rpx;
  border-radius: 32rpx;
  background: $gradient-accent;
}
.my-rank-badge-text { font-size: 22rpx; color: #0A0C14; font-weight: 700; }
</style>

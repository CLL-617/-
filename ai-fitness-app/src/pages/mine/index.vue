<template>
  <view class="mine-page" :style="themeStore.pageStyle">
    <!-- 状态栏占位 -->
    <view :style="{ height: statusBarHeight + 'px' }"></view>

    <!-- 个人资料头部 -->
    <view class="profile-header animate-fade-in-up">
      <view class="avatar-wrap">
        <image class="avatar" :src="userStore.userInfo?.avatarUrl || '/static/images/default-avatar.png'" />
        <view class="avatar-ring"></view>
        <view class="avatar-glow"></view>
      </view>
      <text class="nickname">{{ userStore.userInfo?.nickName || '未登录' }}</text>
      <text class="user-badge" v-if="userStore.isLoggedIn">健身达人</text>
    </view>

    <!-- 目标卡片 -->
    <view class="goal-card animate-fade-in-up delay-1" v-if="userStore.isLoggedIn">
      <view class="goal-glow"></view>
      <view class="goal-content">
        <view class="goal-item">
          <text class="goal-value">{{ userStore.userInfo?.targetWeight }}kg</text>
          <text class="goal-label">目标体重</text>
        </view>
        <view class="goal-divider"></view>
        <view class="goal-item">
          <text class="goal-value">{{ userStore.weightDiff }}kg</text>
          <text class="goal-label">还需减重</text>
        </view>
        <view class="goal-divider"></view>
        <view class="goal-item">
          <text class="goal-value">{{ userStore.bmi }}</text>
          <text class="goal-label">BMI</text>
        </view>
      </view>
    </view>

    <button v-if="!userStore.isLoggedIn" class="login-btn animate-fade-in-up delay-1" @click="goLogin">
      登录 / 注册
    </button>

    <!-- 菜单列表 -->
    <view class="menu-section animate-fade-in-up delay-2">
      <view class="menu-card">
        <view class="menu-item" @click="goProfile">
          <view class="menu-icon-wrap">
            <text class="menu-icon">👤</text>
          </view>
          <text class="menu-text">编辑资料</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="goHistory">
          <view class="menu-icon-wrap">
            <text class="menu-icon">📊</text>
          </view>
          <text class="menu-text">历史记录</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="goWorkoutLog">
          <view class="menu-icon-wrap">
            <text class="menu-icon">🏋️</text>
          </view>
          <text class="menu-text">运动记录</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="goBodyStats">
          <view class="menu-icon-wrap">
            <text class="menu-icon">📏</text>
          </view>
          <text class="menu-text">身体数据</text>
          <text class="menu-arrow">›</text>
        </view>
      </view>

      <view class="menu-card">
        <view class="menu-item" @click="goHealthReport">
          <view class="menu-icon-wrap">
            <text class="menu-icon">📋</text>
          </view>
          <text class="menu-text">健康报告</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="goBodyFat">
          <view class="menu-icon-wrap">
            <text class="menu-icon">📊</text>
          </view>
          <text class="menu-text">体脂率计算</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="goSleep">
          <view class="menu-icon-wrap">
            <text class="menu-icon">😴</text>
          </view>
          <text class="menu-text">睡眠记录</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="goProgressPhotos">
          <view class="menu-icon-wrap">
            <text class="menu-icon">📷</text>
          </view>
          <text class="menu-text">进度照片</text>
          <text class="menu-arrow">›</text>
        </view>
      </view>

      <view class="menu-card">
        <view class="menu-item" @click="goLeaderboard">
          <view class="menu-icon-wrap rank-icon-bg">
            <text class="menu-icon">🏆</text>
          </view>
          <text class="menu-text">运动排行榜</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="goTheme">
          <view class="menu-icon-wrap">
            <text class="menu-icon">🎨</text>
          </view>
          <text class="menu-text">主题设置</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="handleLogout" v-if="userStore.isLoggedIn">
          <view class="menu-icon-wrap logout-icon-bg">
            <text class="menu-icon">🚪</text>
          </view>
          <text class="menu-text logout-text">退出登录</text>
          <text class="menu-arrow">›</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useUserStore } from '@/store/user'
import { useThemeStore } from '@/store/theme'
import { onShow } from '@dcloudio/uni-app'

const userStore = useUserStore()
const themeStore = useThemeStore()
const statusBarHeight = ref(20)

onMounted(() => {
  const sysInfo = uni.getSystemInfoSync()
  statusBarHeight.value = sysInfo.statusBarHeight || 20
})

onShow(() => {
  if (userStore.isLoggedIn) {
    userStore.fetchProfile()
  }
})

function goProfile() { uni.navigateTo({ url: '/pages/mine/profile' }) }
function goHistory() { uni.navigateTo({ url: '/pages/mine/history' }) }
function goWorkoutLog() { uni.navigateTo({ url: '/pages/training/log' }) }
function goBodyStats() { uni.navigateTo({ url: '/pages/mine/body-stats' }) }
function goHealthReport() { uni.navigateTo({ url: '/pages/mine/health-report' }) }
function goBodyFat() { uni.navigateTo({ url: '/pages/mine/body-fat' }) }
function goSleep() { uni.navigateTo({ url: '/pages/mine/sleep' }) }
function goProgressPhotos() { uni.navigateTo({ url: '/pages/mine/progress-photos' }) }
function goTheme() { uni.navigateTo({ url: '/pages/mine/theme' }) }
function goLeaderboard() { uni.navigateTo({ url: '/pages/mine/leaderboard' }) }
function goLogin() { uni.navigateTo({ url: '/pages/login/index' }) }
function handleLogout() {
  userStore.logout()
  uni.redirectTo({ url: '/pages/login/index' })
}
</script>

<style lang="scss" scoped>
.mine-page {
  @extend %page-container;
  padding-bottom: calc(env(safe-area-inset-bottom) + 180rpx);
}

/* 个人资料头部 */
.profile-header {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 48rpx 0 32rpx;
}
.avatar-wrap {
  position: relative;
  width: 180rpx;
  height: 180rpx;
}
.avatar {
  width: 160rpx;
  height: 160rpx;
  border-radius: 50%;
  position: absolute;
  top: 10rpx;
  left: 10rpx;
  z-index: 2;
}
.avatar-ring {
  position: absolute;
  top: 0;
  left: 0;
  width: 180rpx;
  height: 180rpx;
  border-radius: 50%;
  background: linear-gradient(135deg, #7C4DFF, #6C63FF);
  animation: spin 4s linear infinite;
  z-index: 1;
}
.avatar-glow {
  position: absolute;
  top: -20rpx;
  left: -20rpx;
  width: 220rpx;
  height: 220rpx;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(124, 77, 255, 0.2) 0%, transparent 70%);
  z-index: 0;
}
@keyframes spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
.nickname {
  font-size: 40rpx;
  font-weight: 800;
  color: $text-primary;
  margin-top: 24rpx;
  letter-spacing: 2rpx;
}
.user-badge {
  font-size: $font-caption;
  color: #7C4DFF;
  margin-top: 12rpx;
  background: rgba(124, 77, 255, 0.12);
  padding: 6rpx 24rpx;
  border-radius: 20rpx;
  border: 1rpx solid rgba(124, 77, 255, 0.2);
}

/* 登录按钮 */
.login-btn {
  width: 60%;
  height: 88rpx;
  background: linear-gradient(135deg, #7C4DFF, #6C63FF);
  color: #fff;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 44rpx;
  margin: 0 auto 32rpx;
  border: none;
  box-shadow: 0 8rpx 32rpx rgba(124, 77, 255, 0.4);
  transition: all 0.3s ease;
}
.login-btn:active { transform: scale(0.97); }

/* 目标卡片 */
.goal-card {
  position: relative;
  background: linear-gradient(145deg, rgba(124, 77, 255, 0.12), rgba(124, 77, 255, 0.04));
  backdrop-filter: blur(24px);
  border: 1rpx solid rgba(124, 77, 255, 0.2);
  border-radius: 28rpx;
  padding: 32rpx;
  margin-bottom: 24rpx;
  overflow: hidden;
}
.goal-glow {
  position: absolute;
  top: -30rpx;
  right: -30rpx;
  width: 160rpx;
  height: 160rpx;
  background: radial-gradient(circle, rgba(124, 77, 255, 0.15) 0%, transparent 70%);
  pointer-events: none;
}
.goal-content {
  display: flex;
  justify-content: space-around;
  align-items: center;
  position: relative;
  z-index: 1;
}
.goal-item { text-align: center; }
.goal-value {
  font-size: 44rpx;
  font-weight: 800;
  background: linear-gradient(135deg, #7C4DFF, #B388FF);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.goal-label { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 8rpx; }
.goal-divider { width: 1rpx; height: 64rpx; background: rgba(255, 255, 255, 0.08); }

/* 菜单 */
.menu-section {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}
.menu-card {
  background: linear-gradient(145deg, rgba(255, 255, 255, 0.06), rgba(255, 255, 255, 0.02));
  backdrop-filter: blur(24px);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 24rpx;
  overflow: hidden;
}
.menu-item {
  display: flex;
  align-items: center;
  padding: 28rpx 32rpx;
  border-bottom: 1rpx solid rgba(255, 255, 255, 0.04);
  transition: background 0.2s;
}
.menu-item:last-child { border-bottom: none; }
.menu-item:active { background: rgba(124, 77, 255, 0.06); }
.menu-icon-wrap {
  width: 64rpx;
  height: 64rpx;
  border-radius: 18rpx;
  background: rgba(255, 255, 255, 0.06);
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 24rpx;
}
.rank-icon-bg { background: rgba(255, 215, 0, 0.12); }
.logout-icon-bg { background: rgba(255, 112, 67, 0.12); }
.menu-icon { font-size: 32rpx; }
.menu-text { flex: 1; font-size: $font-body; color: $text-primary; }
.logout-text { color: #FF7043; }
.menu-arrow { font-size: 32rpx; color: $text-muted; font-weight: 300; }
</style>

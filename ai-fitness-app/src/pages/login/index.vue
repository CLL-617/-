<template>
  <view class="login-page" :style="themeStore.pageStyle">
    <view class="login-bg">
      <view class="bg-orb bg-orb-1"></view>
      <view class="bg-orb bg-orb-2"></view>
      <view class="bg-orb bg-orb-3"></view>
    </view>

    <view class="login-logo animate-fade-in-up">
      <view class="logo-icon-wrap">
        <text class="logo-icon">💪</text>
        <view class="logo-ring"></view>
      </view>
      <text class="logo-title">AI 健身减脂助手</text>
      <text class="logo-sub">你的私人健身教练</text>
    </view>

    <view class="login-form animate-fade-in-up delay-2">
      <button class="login-btn" open-type="chooseAvatar" @chooseavatar="onChooseAvatar">
        微信一键登录
      </button>
      <view class="login-agreement" @click="agreed = !agreed">
        <view class="checkbox-wrap" :class="{ checked: agreed }">
          <text class="checkbox-icon" v-if="agreed">✓</text>
        </view>
        <text class="agreement-text">我已阅读并同意《用户协议》和《隐私政策》</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'
import { useUserStore } from '@/store/user'
import { login } from '@/api/user'
import { useThemeStore } from '@/store/theme'

const userStore = useUserStore()
const themeStore = useThemeStore()
const agreed = ref(false)

async function onChooseAvatar(e) {
  if (!agreed.value) {
    uni.showToast({ title: '请先同意协议', icon: 'none' })
    return
  }
  const avatarUrl = e.detail.avatarUrl
  try {
    uni.showLoading({ title: '登录中...' })
    const res = await login({ avatarUrl })
    if (res?.data) {
      userStore.setUser(res.data)
      uni.switchTab({ url: '/pages/training/index' })
    }
  } catch (err) {
    uni.showToast({ title: '登录失败', icon: 'none' })
  } finally {
    uni.hideLoading()
  }
}
</script>

<style lang="scss" scoped>
.login-page {
  @extend %page-container;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
}
.login-bg {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  pointer-events: none;
}
.bg-orb {
  position: absolute;
  border-radius: 50%;
  filter: blur(80rpx);
}
.bg-orb-1 {
  width: 400rpx;
  height: 400rpx;
  background: rgba(255, 255, 255, 0.12);
  top: -100rpx;
  right: -80rpx;
  animation: float 6s ease-in-out infinite;
}
.bg-orb-2 {
  width: 300rpx;
  height: 300rpx;
  background: rgba(255, 255, 255, 0.1);
  bottom: 200rpx;
  left: -80rpx;
  animation: float 8s ease-in-out infinite reverse;
}
.bg-orb-3 {
  width: 200rpx;
  height: 200rpx;
  background: rgba(255, 112, 67, 0.08);
  top: 40%;
  right: -40rpx;
  animation: float 7s ease-in-out infinite;
}
@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-30rpx); }
}
.login-logo {
  text-align: center;
  margin-bottom: 120rpx;
  position: relative;
  z-index: 1;
}
.logo-icon-wrap {
  position: relative;
  display: inline-block;
  margin-bottom: 32rpx;
}
.logo-icon { font-size: 120rpx; display: block; position: relative; z-index: 1; }
.logo-ring {
  position: absolute;
  top: -20rpx;
  left: -20rpx;
  right: -20rpx;
  bottom: -20rpx;
  border-radius: 50%;
  border: 3rpx solid rgba(255, 255, 255, 0.2);
  animation: pulse 2s infinite;
}
.logo-title {
  font-size: 48rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
  letter-spacing: 2rpx;
}
.logo-sub { font-size: $font-body; color: $text-secondary; display: block; margin-top: 16rpx; }
.login-form { width: 100%; position: relative; z-index: 1; }
.login-btn {
  width: 100%;
  height: 100rpx;
  background: $gradient-accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 50rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 12rpx 40rpx rgba(255, 255, 255, 0.35);
  transition: all 0.3s ease;
}
.login-btn:active { transform: scale(0.97); box-shadow: 0 6rpx 20rpx rgba(255, 255, 255, 0.25); }
.login-agreement {
  display: flex;
  align-items: center;
  justify-content: center;
  margin-top: 32rpx;
  gap: 12rpx;
  padding: 16rpx;
}
.checkbox-wrap {
  width: 36rpx;
  height: 36rpx;
  border-radius: 8rpx;
  border: 2rpx solid rgba(255, 255, 255, 0.3);
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
  flex-shrink: 0;
}
.checkbox-wrap.checked {
  background: #7C4DFF;
  border-color: #7C4DFF;
}
.checkbox-icon {
  font-size: 22rpx;
  color: #fff;
  font-weight: 700;
}
.agreement-text { font-size: $font-caption; color: $text-muted; }
</style>

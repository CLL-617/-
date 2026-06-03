<script setup>
import { onLaunch } from '@dcloudio/uni-app'
import { useThemeStore } from '@/store/theme'

onLaunch(() => {
  if (wx.cloud) {
    wx.cloud.init({
      env: 'cloudbase-d0gxurob17c7f3e83',
      traceUser: true
    })
  }

  // Apply saved theme
  const themeStore = useThemeStore()
  themeStore.init()
})
</script>

<style lang="scss">
@import './uni.scss';

page {
  background-color: #0A0C14;
  color: #FFFFFF;
  font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Roboto, sans-serif;
  font-size: 28rpx;
  -webkit-font-smoothing: antialiased;
}

// 全局页面切换动画
uni-page-body {
  animation: fadeIn 0.35s ease;
}

// 输入框全局样式
uni-input, uni-textarea {
  caret-color: $accent;
}

// 滚动条隐藏
::-webkit-scrollbar {
  display: none;
}

// picker 全局样式
uni-picker {
  .picker-text {
    color: $text-primary;
  }
}
</style>

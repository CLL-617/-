<template>
  <view class="chat-page" :style="themeStore.pageStyle">
    <view class="chat-header">
      <text class="back-btn" @click="goBack">←</text>
      <text class="header-title">AI 教练对话</text>
      <view class="clear-btn" @click="clearChat">
        <text class="clear-text">清空</text>
      </view>
    </view>

    <!-- 消息列表 -->
    <scroll-view scroll-y class="chat-list" :scroll-into-view="scrollTarget" scroll-with-animation>
      <view class="welcome-msg" v-if="messages.length === 0">
        <text class="welcome-icon">🤖</text>
        <text class="welcome-title">你好！我是你的 AI 健身教练</text>
        <text class="welcome-desc">可以问我任何健身、饮食、训练相关的问题</text>
      </view>

      <view
        v-for="(msg, i) in messages"
        :key="i"
        :id="'msg-' + i"
        class="msg-item"
        :class="msg.role"
      >
        <view class="msg-avatar" v-if="msg.role === 'assistant'">
          <text>🤖</text>
        </view>
        <view class="msg-bubble" :class="msg.role">
          <text class="msg-text" :class="{ loading: msg.loading }">{{ msg.content }}</text>
        </view>
      </view>

      <view id="chat-bottom"></view>
    </scroll-view>

    <!-- 输入区域 -->
    <view class="input-bar">
      <input
        class="chat-input"
        v-model="inputText"
        placeholder="问我任何健身问题..."
        placeholder-class="input-placeholder"
        confirm-type="send"
        @confirm="sendMessage"
        :disabled="isLoading"
      />
      <view class="send-btn" :class="{ active: inputText.trim() }" @click="sendMessage">
        <text class="send-text">发送</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, nextTick } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import { useThemeStore } from '@/store/theme'
import { useUserStore } from '@/store/user'
import { chatWithAI } from '@/api/ai'

const themeStore = useThemeStore()
const userStore = useUserStore()

const messages = ref([])
const inputText = ref('')
const isLoading = ref(false)
const scrollTarget = ref('')

onLoad((options) => {
  if (options?.question) {
    inputText.value = decodeURIComponent(options.question)
    sendMessage()
  }
})

function goBack() { uni.navigateBack() }

function clearChat() {
  messages.value = []
}

async function sendMessage() {
  const text = inputText.value.trim()
  if (!text || isLoading.value) return

  messages.value.push({ role: 'user', content: text })
  inputText.value = ''
  scrollToBottom()

  isLoading.value = true
  messages.value.push({ role: 'assistant', content: '思考中...', loading: true })
  scrollToBottom()

  try {
    const context = {
      userName: userStore.userInfo?.nickName || '用户',
      weight: userStore.userInfo?.currentWeight,
      height: userStore.userInfo?.height,
      target: userStore.userInfo?.targetWeight
    }

    const res = await chatWithAI({
      message: text,
      history: messages.value.slice(0, -1).map(m => ({
        role: m.role,
        content: m.content
      })),
      context
    })

    const lastMsg = messages.value[messages.value.length - 1]
    if (res?.data?.reply) {
      lastMsg.content = res.data.reply
    } else {
      lastMsg.content = '抱歉，暂时无法回答这个问题。请稍后再试。'
    }
    lastMsg.loading = false
  } catch (e) {
    console.error('AI 对话失败:', e)
    const lastMsg = messages.value[messages.value.length - 1]
    lastMsg.content = '网络错误，请稍后再试。'
    lastMsg.loading = false
  } finally {
    isLoading.value = false
    scrollToBottom()
  }
}

function scrollToBottom() {
  nextTick(() => {
    scrollTarget.value = ''
    setTimeout(() => {
      scrollTarget.value = 'chat-bottom'
    }, 50)
  })
}
</script>

<style lang="scss" scoped>
.chat-page {
  display: flex;
  flex-direction: column;
  height: 100vh;
  background-color: $bg-primary;
  box-sizing: border-box;
}

.chat-header {
  display: flex;
  align-items: center;
  padding: 20rpx 32rpx;
  background: rgba(10, 12, 20, 0.9);
  backdrop-filter: blur(20px);
  border-bottom: 1rpx solid rgba(255, 255, 255, 0.06);
}
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.back-btn:active { opacity: 0.6; }
.header-title { flex: 1; font-size: $font-title; font-weight: 700; color: $text-primary; text-align: center; }
.clear-btn { padding: 8rpx 20rpx; }
.clear-text { font-size: $font-caption; color: $text-secondary; }

/* 消息列表 */
.chat-list {
  flex: 1;
  padding: 24rpx 32rpx;
}

.welcome-msg {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 80rpx 40rpx;
}
.welcome-icon { font-size: 100rpx; margin-bottom: 24rpx; }
.welcome-title { font-size: 32rpx; font-weight: 700; color: $text-primary; margin-bottom: 12rpx; }
.welcome-desc { font-size: $font-caption; color: $text-secondary; text-align: center; }

.msg-item {
  display: flex;
  gap: 16rpx;
  margin-bottom: 24rpx;
  animation: fadeInUp 0.3s ease;
}
.msg-item.user { flex-direction: row-reverse; }
.msg-avatar {
  width: 64rpx;
  height: 64rpx;
  border-radius: 20rpx;
  background: rgba(124, 77, 255, 0.15);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32rpx;
  flex-shrink: 0;
}
.msg-bubble {
  max-width: 75%;
  padding: 24rpx 28rpx;
  border-radius: 24rpx;
  position: relative;
}
.msg-bubble.user {
  background: linear-gradient(135deg, #7C4DFF, #6C63FF);
  border-bottom-right-radius: 8rpx;
}
.msg-bubble.assistant {
  background: rgba(255, 255, 255, 0.06);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-bottom-left-radius: 8rpx;
}
.msg-text {
  font-size: $font-body;
  line-height: 1.6;
  word-break: break-all;
}
.msg-bubble.user .msg-text { color: #fff; }
.msg-bubble.assistant .msg-text { color: $text-primary; }
.msg-text.loading { color: $text-muted; animation: pulse 1.5s infinite; }

/* 输入区域 */
.input-bar {
  display: flex;
  align-items: center;
  gap: 16rpx;
  padding: 20rpx 32rpx;
  padding-bottom: calc(20rpx + env(safe-area-inset-bottom));
  background: rgba(10, 12, 20, 0.95);
  backdrop-filter: blur(20px);
  border-top: 1rpx solid rgba(255, 255, 255, 0.06);
}
.chat-input {
  flex: 1;
  height: 80rpx;
  background: rgba(255, 255, 255, 0.06);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 40rpx;
  padding: 0 28rpx;
  color: $text-primary;
  font-size: $font-body;
}
.input-placeholder { color: $text-muted; }
.send-btn {
  width: 80rpx;
  height: 80rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s;
}
.send-btn.active {
  background: linear-gradient(135deg, #7C4DFF, #6C63FF);
  box-shadow: 0 4rpx 16rpx rgba(124, 77, 255, 0.4);
}
.send-text { font-size: $font-caption; color: $text-secondary; font-weight: 600; }
.send-btn.active .send-text { color: #fff; }
</style>

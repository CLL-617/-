<template>
  <view class="checkin-page" :style="themeStore.pageStyle">
    <view class="form-card animate-fade-in-up">
      <view class="form-title-row">
        <text class="form-title">今日打卡</text>
        <view class="form-title-dot"></view>
      </view>

      <view class="form-item animate-fade-in-up delay-1">
        <text class="form-label">今日体重 (kg)</text>
        <input class="form-input" type="digit" v-model="form.weight" placeholder="请输入体重" />
      </view>

      <view class="form-item animate-fade-in-up delay-2">
        <text class="form-label">运动时长 (分钟)</text>
        <input class="form-input" type="number" v-model="form.exerciseMinutes" placeholder="请输入时长" />
      </view>

      <view class="form-item animate-fade-in-up delay-2">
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

      <view class="form-item animate-fade-in-up delay-3">
        <text class="form-label">备注</text>
        <textarea class="form-textarea" v-model="form.note" placeholder="今天状态如何？" />
      </view>
    </view>

    <button class="submit-btn animate-fade-in-up delay-4" @click="handleSubmit" :loading="loading">确认打卡</button>
  </view>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { checkin } from '@/api/checkin'
import { getToday } from '@/utils/date'
import { useThemeStore } from '@/store/theme'

const themeStore = useThemeStore()
const loading = ref(false)
const form = reactive({
  weight: '',
  exerciseMinutes: '',
  exerciseType: 'chest',
  note: ''
})

const types = [
  { value: 'chest', label: '胸部', icon: '💪' },
  { value: 'back', label: '背部', icon: '🔙' },
  { value: 'leg', label: '腿部', icon: '🦵' },
  { value: 'shoulder', label: '肩部', icon: '🤷' },
  { value: 'hiit', label: 'HIIT', icon: '🔥' }
]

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
    uni.showToast({ title: '打卡成功！', icon: 'success' })
    setTimeout(() => uni.navigateBack(), 1500)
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
.checkin-page { @extend %page-container; }
.form-card {
  @extend %card-glow;
  margin-bottom: 32rpx;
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
  background: radial-gradient(circle, rgba(255, 255, 255, 0.06) 0%, transparent 70%);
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
  background: $accent;
  animation: pulse 2s infinite;
}
.form-item { margin-bottom: 32rpx; }
.form-label { font-size: $font-body; color: $text-secondary; display: block; margin-bottom: 16rpx; }
.form-input {
  width: 100%;
  height: 88rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 16rpx;
  padding: 0 24rpx;
  color: $text-primary;
  font-size: $font-body;
  transition: border-color 0.3s;
}
.form-input:focus { border-color: rgba(255, 255, 255, 0.3); }
.form-textarea {
  width: 100%;
  height: 160rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 16rpx;
  padding: 24rpx;
  color: $text-primary;
  font-size: $font-body;
  transition: border-color 0.3s;
}
.form-textarea:focus { border-color: rgba(255, 255, 255, 0.3); }
.type-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16rpx; }
.type-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 24rpx 16rpx;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 16rpx;
  border: 2rpx solid transparent;
  transition: all 0.3s ease;
}
.type-item:active { transform: scale(0.95); }
.type-item.active {
  border-color: $accent;
  background: rgba(255, 255, 255, 0.08);
  box-shadow: 0 0 20rpx rgba(255, 255, 255, 0.15);
}
.type-icon { font-size: 40rpx; margin-bottom: 8rpx; }
.type-name { font-size: $font-caption; color: $text-secondary; }
.type-item.active .type-name { color: $accent; font-weight: 600; }
.submit-btn {
  width: 100%;
  height: 96rpx;
  background: $gradient-accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 48rpx;
  box-shadow: 0 8rpx 32rpx rgba(255, 255, 255, 0.3);
  transition: all 0.3s ease;
}
.submit-btn:active { transform: scale(0.97); box-shadow: 0 4rpx 16rpx rgba(255, 255, 255, 0.2); }
</style>

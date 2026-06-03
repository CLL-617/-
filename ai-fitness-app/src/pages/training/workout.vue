<template>
  <view class="workout-page" :style="themeStore.pageStyle">
    <!-- Done state -->
    <view v-if="workout.isDone" class="done-screen">
      <text class="done-icon">🎉</text>
      <text class="done-title">训练完成！</text>
      <text class="done-time">用时 {{ elapsedTime }}</text>
      <text class="done-exercises">完成 {{ workout.totalExercises }} 个动作</text>
      <button class="done-btn" @click="goBack">返回</button>
    </view>

    <!-- Active workout -->
    <view v-else-if="workout.currentExercise" class="active-screen">
      <!-- Progress bar -->
      <view class="progress-bar">
        <view class="progress-fill" :style="{ width: workout.progress + '%' }"></view>
      </view>

      <!-- Exercise Media -->
      <view class="exercise-media" v-if="workout.currentExercise.gifUrl">
        <image
          :src="workout.currentExercise.gifUrl"
          mode="aspectFill"
          class="exercise-gif"
          @error="onMediaError"
        />
      </view>

      <!-- Exercise info -->
      <view class="exercise-info">
        <text class="exercise-name">{{ workout.currentExercise.name }}</text>
        <text class="exercise-desc">{{ workout.currentExercise.description }}</text>
      </view>

      <!-- Set progress -->
      <view class="set-progress">
        <text class="set-text">第 {{ workout.currentSet }} 组 / 共 {{ workout.totalSets }} 组</text>
        <text class="exercise-count">动作 {{ workout.exerciseIndex + 1 }} / {{ workout.totalExercises }}</text>
      </view>

      <!-- Timer display -->
      <view class="timer-section">
        <view class="timer-circle" :class="workout.phase">
          <text class="timer-number">{{ workout.secondsLeft }}</text>
          <text class="timer-label">{{ workout.phase === 'work' ? '秒' : '休息' }}</text>
        </view>
      </view>

      <!-- Controls -->
      <view class="controls">
        <view v-if="workout.phase === 'work'" class="ctrl-btn primary" @click="workout.doneSet()">
          <text class="ctrl-text">完成本组</text>
        </view>
        <view v-if="workout.paused" class="ctrl-btn primary" @click="workout.resume()">
          <text class="ctrl-text">继续</text>
        </view>
        <view v-else-if="workout.phase === 'rest'" class="ctrl-btn secondary" @click="workout.pause()">
          <text class="ctrl-text">暂停</text>
        </view>

        <view class="ctrl-row">
          <view class="ctrl-btn secondary" @click="workout.skipExercise()">
            <text class="ctrl-text">跳过动作</text>
          </view>
          <view class="ctrl-btn danger" @click="confirmQuit">
            <text class="ctrl-text">结束训练</text>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { onLoad, onUnload } from '@dcloudio/uni-app'
import { useWorkoutStore } from '@/store/workout'
import { useTrainingStore } from '@/store/training'
import { useThemeStore } from '@/store/theme'

const workout = useWorkoutStore()
const themeStore = useThemeStore()
const trainingStore = useTrainingStore()

const elapsedTime = ref('00:00')
let elapsedTimer = null

onLoad(async (options) => {
  if (options.id) {
    await trainingStore.fetchPlanDetail(options.id)
    if (trainingStore.currentPlan) {
      workout.startWorkout(trainingStore.currentPlan)
      startElapsedTimer()
    }
  }
})

onUnload(() => {
  clearElapsedTimer()
  workout.cleanup()
})

function startElapsedTimer() {
  elapsedTimer = setInterval(() => {
    if (!workout.startTime) return
    const diff = Math.floor((Date.now() - workout.startTime) / 1000)
    const m = Math.floor(diff / 60)
    const s = diff % 60
    elapsedTime.value = `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`
  }, 1000)
}

function clearElapsedTimer() {
  if (elapsedTimer) {
    clearInterval(elapsedTimer)
    elapsedTimer = null
  }
}

function confirmQuit() {
  uni.showModal({
    title: '结束训练',
    content: '确定要提前结束训练吗？',
    success: (res) => {
      if (res.confirm) {
        workout.finish()
        clearElapsedTimer()
      }
    }
  })
}

function onMediaError() {}

function goBack() {
  uni.navigateBack()
}
</script>

<style lang="scss" scoped>
.workout-page { @extend %page-container; }

.progress-bar {
  height: 8rpx;
  background: rgba(255, 255, 255, 0.06);
  border-radius: 4rpx;
  margin-bottom: 32rpx;
  overflow: hidden;
}
.progress-fill {
  height: 100%;
  background: $gradient-accent;
  border-radius: 4rpx;
  transition: width 0.3s;
  box-shadow: 0 0 12rpx rgba(255, 255, 255, 0.4);
}

.exercise-media {
  display: flex;
  justify-content: center;
  margin-bottom: 24rpx;
}
.exercise-gif {
  width: 300rpx;
  height: 300rpx;
  border-radius: 24rpx;
  border: 2rpx solid rgba(255, 255, 255, 0.08);
  box-shadow: 0 8rpx 32rpx rgba(0, 0, 0, 0.3);
}
.exercise-info { text-align: center; margin-bottom: 24rpx; }
.exercise-name {
  font-size: 48rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.exercise-desc { font-size: $font-caption; color: $text-secondary; display: block; margin-top: 12rpx; }

.set-progress { text-align: center; margin-bottom: 48rpx; }
.set-text { font-size: $font-body; color: $accent; display: block; font-weight: 600; }
.exercise-count { font-size: $font-caption; color: $text-muted; display: block; margin-top: 8rpx; }

.timer-section { display: flex; justify-content: center; margin-bottom: 64rpx; }
.timer-circle {
  width: 320rpx;
  height: 320rpx;
  border-radius: 50%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  border: 8rpx solid transparent;
  background: linear-gradient($bg-primary, $bg-primary) padding-box,
              $gradient-accent border-box;
  position: relative;
  box-shadow: 0 0 40rpx rgba(255, 255, 255, 0.15);
}
.timer-circle.rest {
  background: linear-gradient($bg-primary, $bg-primary) padding-box,
              linear-gradient(135deg, #4CAF50, #8BC34A) border-box;
  box-shadow: 0 0 40rpx rgba(76, 175, 80, 0.15);
}
.timer-number { font-size: 96rpx; font-weight: 800; color: $text-primary; }
.timer-label { font-size: $font-caption; color: $text-secondary; }

.controls { display: flex; flex-direction: column; gap: 24rpx; }
.ctrl-row { display: flex; gap: 24rpx; }
.ctrl-btn {
  flex: 1;
  height: 96rpx;
  border-radius: 48rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
}
.ctrl-btn:active { transform: scale(0.97); }
.ctrl-btn.primary {
  background: $gradient-accent;
  box-shadow: 0 8rpx 32rpx rgba(255, 255, 255, 0.3);
}
.ctrl-btn.primary .ctrl-text { color: $bg-primary; font-weight: 700; }
.ctrl-btn.secondary {
  background: rgba(255, 255, 255, 0.06);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
}
.ctrl-btn.secondary .ctrl-text { color: $text-primary; }
.ctrl-btn.danger {
  background: rgba(255, 112, 67, 0.12);
  border: 1rpx solid rgba(255, 112, 67, 0.2);
}
.ctrl-btn.danger .ctrl-text { color: #FF7043; }
.ctrl-text { font-size: $font-body; }

.done-screen {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 80vh;
  animation: fadeInUp 0.6s ease;
}
.done-icon { font-size: 120rpx; margin-bottom: 32rpx; }
.done-title {
  font-size: 56rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 16rpx;
}
.done-time { font-size: $font-body; color: $accent; margin-bottom: 8rpx; font-weight: 600; }
.done-exercises { font-size: $font-caption; color: $text-secondary; margin-bottom: 64rpx; }
.done-btn {
  width: 400rpx;
  height: 96rpx;
  background: $gradient-accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 48rpx;
  box-shadow: 0 8rpx 32rpx rgba(255, 255, 255, 0.3);
  transition: all 0.3s ease;
}
.done-btn:active { transform: scale(0.97); }
</style>

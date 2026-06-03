<template>
  <view class="exercise-item">
    <!-- Media Section -->
    <view class="exercise-media" @click="toggleMedia">
      <video
        v-if="showVideo && videoUrl"
        :src="videoUrl"
        class="media-video"
        :controls="false"
        :autoplay="true"
        :loop="true"
        :muted="true"
        :show-play-btn="false"
        :show-center-play-btn="false"
        object-fit="cover"
      />
      <image
        v-else-if="gifUrl"
        :src="gifUrl"
        mode="aspectFill"
        class="media-img"
        @error="onImgError"
      />
      <view v-else class="media-placeholder">
        <text class="placeholder-icon">💪</text>
      </view>
      <view v-if="videoUrl" class="video-toggle">
        <text class="toggle-text">{{ showVideo ? '图片' : '视频' }}</text>
      </view>
    </view>

    <!-- Info Section -->
    <view class="exercise-info">
      <text class="exercise-name">{{ name }}</text>
      <text class="exercise-desc">{{ description }}</text>
      <view class="exercise-meta">
        <text class="meta-tag">{{ sets }}组 x {{ reps }}次</text>
        <text class="meta-tag">休息{{ restSeconds }}s</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const props = defineProps({
  name: { type: String, default: '' },
  description: { type: String, default: '' },
  gifUrl: { type: String, default: '' },
  videoUrl: { type: String, default: '' },
  sets: { type: Number, default: 0 },
  reps: { type: Number, default: 0 },
  restSeconds: { type: Number, default: 60 }
})

const showVideo = ref(false)
const imgError = ref(false)

function toggleMedia() {
  if (props.videoUrl) {
    showVideo.value = !showVideo.value
  }
}

function onImgError() {
  imgError.value = true
}
</script>

<style lang="scss" scoped>
.exercise-item {
  @extend %card-gradient;
  display: flex;
  gap: 24rpx;
  margin-bottom: $card-gap;
  transition: all 0.3s ease;
}
.exercise-item:active { transform: scale(0.98); }

.exercise-media {
  width: 200rpx;
  height: 200rpx;
  border-radius: 16rpx;
  overflow: hidden;
  flex-shrink: 0;
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  position: relative;
}
.media-img { width: 100%; height: 100%; }
.media-video { width: 100%; height: 100%; }
.media-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(255, 255, 255, 0.04);
}
.placeholder-icon { font-size: 60rpx; }
.video-toggle {
  position: absolute;
  bottom: 8rpx;
  right: 8rpx;
  padding: 4rpx 12rpx;
  background: rgba(0, 0, 0, 0.6);
  backdrop-filter: blur(8px);
  border-radius: 12rpx;
}
.toggle-text { font-size: 18rpx; color: #fff; }

.exercise-info { flex: 1; display: flex; flex-direction: column; justify-content: center; }
.exercise-name { font-size: $font-body; font-weight: 600; color: $text-primary; }
.exercise-desc { font-size: $font-caption; color: $text-secondary; margin-top: 8rpx; line-height: 1.5; }
.exercise-meta { display: flex; gap: 16rpx; margin-top: 16rpx; flex-wrap: wrap; }
.meta-tag {
  font-size: 22rpx;
  color: $accent;
  background: rgba(255, 255, 255, 0.1);
  padding: 6rpx 16rpx;
  border-radius: 8rpx;
  font-weight: 500;
}
</style>

<template>
  <view class="photo-page" :style="themeStore.pageStyle">
    <view class="photo-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">进度照片</text>
        <view class="compare-btn" :class="{ active: compareMode }" @click="toggleCompare">
          <text class="compare-text">{{ compareMode ? '退出对比' : '对比' }}</text>
        </view>
      </view>
    </view>

    <!-- Compare Mode -->
    <view v-if="compareMode" class="compare-section animate-fade-in-up delay-1">
      <view class="compare-row">
        <view class="compare-slot" @click="pickCompare('before')">
          <image v-if="compareBefore" :src="compareBefore.photoUrl" mode="aspectFill" class="compare-img" />
          <view v-else class="slot-empty">
            <text class="slot-icon">📷</text>
            <text class="slot-text">选择"前"</text>
          </view>
        </view>
        <text class="compare-vs">VS</text>
        <view class="compare-slot" @click="pickCompare('after')">
          <image v-if="compareAfter" :src="compareAfter.photoUrl" mode="aspectFill" class="compare-img" />
          <view v-else class="slot-empty">
            <text class="slot-icon">📷</text>
            <text class="slot-text">选择"后"</text>
          </view>
        </view>
      </view>
      <view class="compare-info" v-if="compareBefore && compareAfter">
        <text class="ci-item">{{ compareBefore.date }}</text>
        <text class="ci-arrow">→</text>
        <text class="ci-item">{{ compareAfter.date }}</text>
      </view>
    </view>

    <!-- Add Photo -->
    <view v-if="!compareMode" class="add-section animate-fade-in-up delay-1">
      <view class="add-type-row">
        <view class="type-btn" :class="{ active: photoType === 'front' }" @click="photoType = 'front'">
          <text>正面</text>
        </view>
        <view class="type-btn" :class="{ active: photoType === 'side' }" @click="photoType = 'side'">
          <text>侧面</text>
        </view>
        <view class="type-btn" :class="{ active: photoType === 'back' }" @click="photoType = 'back'">
          <text>背面</text>
        </view>
      </view>
      <view class="add-btns">
        <view class="add-btn" @click="takePhoto">
          <text class="add-icon">📸</text>
          <text class="add-text">拍照</text>
        </view>
        <view class="add-btn" @click="choosePhoto">
          <text class="add-icon">🖼️</text>
          <text class="add-text">相册</text>
        </view>
      </view>
    </view>

    <!-- Photo Timeline -->
    <view class="timeline" v-if="!compareMode">
      <view class="date-group animate-fade-in-up" v-for="(group, gi) in groupedPhotos" :key="group.date" :style="{ animationDelay: (gi * 0.05) + 's' }">
        <view class="date-header">
          <text class="date-text">{{ group.date }}</text>
          <text class="date-count">{{ group.photos.length }}张</text>
        </view>
        <view class="photo-grid">
          <view class="photo-card" v-for="p in group.photos" :key="p._id" @click="previewPhoto(p)">
            <image :src="p.photoUrl" mode="aspectFill" class="photo-img" />
            <view class="photo-tag">
              <text class="tag-text">{{ typeMap[p.type] || '正面' }}</text>
            </view>
            <view class="photo-delete" @click.stop="deletePhoto(p)">
              <text class="del-icon">✕</text>
            </view>
          </view>
        </view>
      </view>
      <view class="empty-state" v-if="!photos.length">
        <text class="empty-icon">📷</text>
        <text class="empty-text">还没有进度照片，点击上方按钮开始记录</text>
      </view>
    </view>

    <!-- Photo Picker for Compare -->
    <view class="modal-mask" v-if="showPicker" @click="showPicker = false">
      <view class="modal-content" @click.stop>
        <text class="modal-title">选择照片</text>
        <scroll-view scroll-y class="picker-list">
          <view class="picker-item" v-for="p in photos" :key="p._id" @click="selectForCompare(p)">
            <image :src="p.photoUrl" mode="aspectFill" class="picker-img" />
            <view class="picker-info">
              <text class="picker-date">{{ p.date }}</text>
              <text class="picker-type">{{ typeMap[p.type] }}</text>
            </view>
          </view>
        </scroll-view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useThemeStore } from '@/store/theme'
import { getToday } from '@/utils/date'

const themeStore = useThemeStore()

const photos = ref([])
const photoType = ref('front')
const compareMode = ref(false)
const compareBefore = ref(null)
const compareAfter = ref(null)
const showPicker = ref(false)
const pickSlot = ref('before')

const typeMap = { front: '正面', side: '侧面', back: '背面' }

const groupedPhotos = computed(() => {
  const groups = {}
  photos.value.forEach(p => {
    if (!groups[p.date]) groups[p.date] = { date: p.date, photos: [] }
    groups[p.date].photos.push(p)
  })
  return Object.values(groups).sort((a, b) => b.date.localeCompare(a.date))
})

onMounted(async () => {
  await loadPhotos()
})

async function loadPhotos() {
  try {
    const res = await wx.cloud.callFunction({
      name: 'photos',
      data: { action: 'getPhotos', days: 180 }
    })
    if (res.result?.data) photos.value = res.result.data
  } catch (e) {}
}

function takePhoto() {
  uni.chooseImage({
    count: 1,
    sourceType: ['camera'],
    sizeType: ['compressed'],
    success: (res) => uploadPhoto(res.tempFilePaths[0])
  })
}

function choosePhoto() {
  uni.chooseImage({
    count: 1,
    sourceType: ['album'],
    sizeType: ['compressed'],
    success: (res) => uploadPhoto(res.tempFilePaths[0])
  })
}

async function uploadPhoto(filePath) {
  uni.showLoading({ title: '上传中...' })
  try {
    // Upload to cloud storage
    const uploadRes = await wx.cloud.callFunction({
      name: 'photos',
      data: { action: 'getUploadUrl', filePath }
    })

    if (!uploadRes.result?.data?.fileID) {
      uni.hideLoading()
      uni.showToast({ title: '上传失败', icon: 'none' })
      return
    }

    const fileID = uploadRes.result.data.fileID

    // Save record
    await wx.cloud.callFunction({
      name: 'photos',
      data: {
        action: 'addPhoto',
        date: getToday(),
        photoUrl: fileID,
        type: photoType.value,
        note: ''
      }
    })

    uni.hideLoading()
    uni.showToast({ title: '保存成功', icon: 'success' })
    await loadPhotos()
  } catch (e) {
    uni.hideLoading()
    uni.showToast({ title: '请先部署 photos 云函数', icon: 'none' })
  }
}

function toggleCompare() {
  compareMode.value = !compareMode.value
  if (!compareMode.value) {
    compareBefore.value = null
    compareAfter.value = null
  }
}

function pickCompare(slot) {
  pickSlot.value = slot
  showPicker.value = true
}

function selectForCompare(p) {
  if (pickSlot.value === 'before') compareBefore.value = p
  else compareAfter.value = p
  showPicker.value = false
}

function previewPhoto(p) {
  uni.previewImage({
    urls: [p.photoUrl],
    current: p.photoUrl
  })
}

function deletePhoto(p) {
  uni.showModal({
    title: '删除照片',
    content: '确定要删除这张进度照片吗？',
    success: async (res) => {
      if (!res.confirm) return
      await wx.cloud.callFunction({
        name: 'photos',
        data: { action: 'deletePhoto', photoId: p._id }
      })
      await loadPhotos()
      uni.showToast({ title: '已删除', icon: 'success' })
    }
  })
}

function goBack() { uni.navigateBack() }
</script>

<style lang="scss" scoped>
.photo-page { @extend %page-container; }
.photo-header { margin-bottom: 24rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }
.compare-btn {
  margin-left: auto;
  padding: 10rpx 24rpx;
  background: rgba(255, 255, 255, 0.06);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 24rpx;
  transition: all 0.3s ease;
}
.compare-btn.active {
  background: rgba(255, 112, 67, 0.15);
  border-color: rgba(255, 112, 67, 0.3);
}
.compare-btn:active { transform: scale(0.95); }
.compare-text { font-size: $font-caption; color: $text-primary; }

.compare-section {
  @extend %card-glow;
  margin-bottom: $card-gap;
}
.compare-row { display: flex; align-items: center; gap: 16rpx; }
.compare-slot {
  flex: 1;
  height: 320rpx;
  border-radius: 16rpx;
  overflow: hidden;
  border: 2rpx dashed rgba(255, 255, 255, 0.1);
  position: relative;
}
.compare-img { width: 100%; height: 100%; }
.slot-empty {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: rgba(255, 255, 255, 0.03);
}
.slot-icon { font-size: 48rpx; margin-bottom: 8rpx; }
.slot-text { font-size: $font-caption; color: $text-muted; }
.compare-vs {
  font-size: 24rpx;
  font-weight: 800;
  color: $text-muted;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.compare-info {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 16rpx;
  margin-top: 20rpx;
  padding-top: 16rpx;
  border-top: 1rpx solid rgba(255, 255, 255, 0.06);
}
.ci-item { font-size: $font-caption; color: $text-secondary; }
.ci-arrow { font-size: $font-caption; color: $text-muted; }

.add-section {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.add-type-row { display: flex; gap: 12rpx; margin-bottom: 20rpx; }
.type-btn {
  flex: 1;
  padding: 16rpx 0;
  text-align: center;
  border-radius: 24rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  font-size: $font-caption;
  color: $text-secondary;
  transition: all 0.3s ease;
}
.type-btn.active {
  background: $gradient-accent;
  color: $bg-primary;
  font-weight: 600;
  border-color: transparent;
}
.add-btns { display: flex; gap: 16rpx; }
.add-btn {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12rpx;
  padding: 28rpx 0;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 20rpx;
  transition: all 0.3s ease;
}
.add-btn:active { background: rgba(255, 255, 255, 0.1); transform: scale(0.97); }
.add-icon { font-size: 36rpx; }
.add-text { font-size: $font-body; color: $text-primary; }

.timeline { display: flex; flex-direction: column; gap: 24rpx; }
.date-group {}
.date-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16rpx;
}
.date-text { font-size: $font-body; font-weight: 600; color: $text-primary; }
.date-count { font-size: $font-caption; color: $text-muted; }
.photo-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12rpx; }
.photo-card {
  position: relative;
  border-radius: 12rpx;
  overflow: hidden;
  aspect-ratio: 3/4;
  border: 1rpx solid rgba(255, 255, 255, 0.06);
}
.photo-img { width: 100%; height: 100%; }
.photo-tag {
  position: absolute;
  bottom: 8rpx;
  left: 8rpx;
  padding: 4rpx 12rpx;
  background: rgba(0, 0, 0, 0.6);
  backdrop-filter: blur(8px);
  border-radius: 8rpx;
}
.tag-text { font-size: 18rpx; color: #fff; }
.photo-delete {
  position: absolute;
  top: 8rpx;
  right: 8rpx;
  width: 40rpx;
  height: 40rpx;
  background: rgba(0, 0, 0, 0.5);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}
.del-icon { font-size: 20rpx; color: #fff; }

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 80rpx 0;
}
.empty-icon { font-size: 80rpx; margin-bottom: 16rpx; }
.empty-text { font-size: $font-caption; color: $text-muted; }

.modal-mask {
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(0, 0, 0, 0.7);
  backdrop-filter: blur(8rpx);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 999;
}
.modal-content {
  width: 85%;
  height: 60vh;
  background: rgba(18, 22, 36, 0.95);
  backdrop-filter: blur(20px);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 32rpx;
  padding: 40rpx;
  box-shadow: 0 20rpx 60rpx rgba(0, 0, 0, 0.5);
  display: flex;
  flex-direction: column;
}
.modal-title {
  font-size: $font-title;
  font-weight: 700;
  color: $text-primary;
  text-align: center;
  margin-bottom: 24rpx;
}
.picker-list { flex: 1; }
.picker-item {
  display: flex;
  gap: 16rpx;
  align-items: center;
  padding: 16rpx;
  border-bottom: 1rpx solid rgba(255, 255, 255, 0.04);
  transition: background 0.2s;
}
.picker-item:active { background: rgba(255, 255, 255, 0.05); }
.picker-img {
  width: 100rpx;
  height: 130rpx;
  border-radius: 8rpx;
}
.picker-info { flex: 1; }
.picker-date { font-size: $font-body; color: $text-primary; display: block; }
.picker-type { font-size: $font-caption; color: $text-muted; display: block; margin-top: 4rpx; }
</style>

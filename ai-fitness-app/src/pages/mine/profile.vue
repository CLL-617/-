<template>
  <view class="profile-page" :style="themeStore.pageStyle">
    <view class="form-card animate-fade-in-up">
      <view class="form-item">
        <text class="form-label">昵称</text>
        <input class="form-input" type="text" v-model="form.nickName" placeholder="请输入昵称" />
      </view>
      <view class="form-item">
        <text class="form-label">性别</text>
        <picker :range="genderOptions" :range-key="'label'" :value="genderIndex" @change="onGenderChange">
          <text class="form-input picker-text">{{ genderOptions[genderIndex].label }}</text>
        </picker>
      </view>
      <view class="form-item">
        <text class="form-label">年龄</text>
        <input class="form-input" type="number" v-model="form.age" placeholder="请输入年龄" />
      </view>
      <view class="form-item">
        <text class="form-label">身高 (cm)</text>
        <input class="form-input" type="digit" v-model="form.height" />
      </view>
      <view class="form-item">
        <text class="form-label">当前体重 (kg)</text>
        <input class="form-input" type="digit" v-model="form.currentWeight" />
      </view>
      <view class="form-item">
        <text class="form-label">目标体重 (kg)</text>
        <input class="form-input" type="digit" v-model="form.targetWeight" />
      </view>
      <view class="form-item">
        <text class="form-label">活动量</text>
        <picker :range="activityOptions" :range-key="'label'" :value="activityIndex" @change="onActivityChange">
          <text class="form-input picker-text">{{ activityOptions[activityIndex].label }}</text>
        </picker>
      </view>
      <view class="form-item">
        <text class="form-label">生日</text>
        <picker mode="date" :value="form.birthday" @change="form.birthday = $event.detail.value">
          <text class="form-input picker-text">{{ form.birthday || '请选择' }}</text>
        </picker>
      </view>
      <view class="bmi-display" v-if="bmi > 0">
        <text class="bmi-label">当前 BMI</text>
        <text class="bmi-value">{{ bmi }}</text>
      </view>
    </view>
    <button class="save-btn animate-fade-in-up delay-2" @click="handleSave">保存</button>
  </view>
</template>

<script setup>
import { reactive, computed, ref } from 'vue'
import { useUserStore } from '@/store/user'
import { useThemeStore } from '@/store/theme'
import { updateProfile } from '@/api/user'
import { calcBMI } from '@/utils/calc'

const userStore = useUserStore()
const themeStore = useThemeStore()

const genderOptions = [
  { value: 'male', label: '男' },
  { value: 'female', label: '女' }
]
const activityOptions = [
  { value: 1.2, label: '久坐不动' },
  { value: 1.3, label: '轻度活动' },
  { value: 1.4, label: '中度活动' },
  { value: 1.6, label: '高度活动' }
]

const savedGender = userStore.userInfo?.gender || 'male'
const genderIndex = ref(genderOptions.findIndex(g => g.value === savedGender))
const savedActivity = userStore.userInfo?.activityLevel || 1.3
const activityIndex = ref(activityOptions.findIndex(a => a.value === savedActivity))

const form = reactive({
  nickName: userStore.userInfo?.nickName || '',
  gender: savedGender,
  age: userStore.userInfo?.age || '',
  height: userStore.userInfo?.height || '',
  currentWeight: userStore.userInfo?.currentWeight || '',
  targetWeight: userStore.userInfo?.targetWeight || '',
  birthday: userStore.userInfo?.birthday || '',
  activityLevel: savedActivity
})

const bmi = computed(() => calcBMI(parseFloat(form.currentWeight), parseFloat(form.height)))

function onGenderChange(e) {
  genderIndex.value = e.detail.value
  form.gender = genderOptions[genderIndex.value].value
}
function onActivityChange(e) {
  activityIndex.value = e.detail.value
  form.activityLevel = activityOptions[activityIndex.value].value
}

async function handleSave() {
  uni.showLoading({ title: '保存中...' })
  try {
    const saveData = {
      nickName: form.nickName,
      gender: form.gender,
      age: parseInt(form.age) || 0,
      height: parseFloat(form.height) || 0,
      currentWeight: parseFloat(form.currentWeight) || 0,
      targetWeight: parseFloat(form.targetWeight) || 0,
      birthday: form.birthday,
      activityLevel: form.activityLevel
    }
    const saveRes = await updateProfile(saveData)
    if (saveRes?.success) {
      await userStore.fetchProfile()
      uni.hideLoading()
      uni.showToast({ title: '保存成功', icon: 'success' })
      setTimeout(() => uni.navigateBack(), 1000)
    } else {
      uni.hideLoading()
      uni.showToast({ title: '保存失败', icon: 'none' })
    }
  } catch (e) {
    uni.hideLoading()
    uni.showToast({ title: '保存失败: ' + (e.message || '未知错误'), icon: 'none' })
  }
}
</script>

<style lang="scss" scoped>
.profile-page { @extend %page-container; }
.form-card {
  @extend %card-glow;
  margin-bottom: 32rpx;
  position: relative;
  overflow: hidden;
}
.form-card::before {
  content: '';
  position: absolute;
  top: -40rpx;
  right: -40rpx;
  width: 200rpx;
  height: 200rpx;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.06) 0%, transparent 70%);
  pointer-events: none;
}
.form-item { margin-bottom: 32rpx; }
.form-label { font-size: $font-body; color: $text-secondary; display: block; margin-bottom: 12rpx; }
.form-input {
  width: 100%;
  height: 88rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 16rpx;
  padding: 0 24rpx;
  color: $text-primary;
  font-size: $font-body;
  box-sizing: border-box;
  transition: border-color 0.3s;
}
.form-input:focus { border-color: rgba(255, 255, 255, 0.3); }
.picker-text { line-height: 88rpx; }
.bmi-display {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 24rpx 0;
  border-top: 1rpx solid rgba(255, 255, 255, 0.06);
}
.bmi-label { font-size: $font-body; color: $text-secondary; }
.bmi-value {
  font-size: 44rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.save-btn {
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
.save-btn:active { transform: scale(0.97); }
</style>

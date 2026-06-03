<template>
  <view class="bf-page" :style="themeStore.pageStyle">
    <view class="bf-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">体脂率计算</text>
      </view>
      <text class="header-sub">基于美国海军公式 (Navy Method)</text>
    </view>

    <!-- Result Card -->
    <view class="result-card animate-fade-in-up delay-1" v-if="bodyFat !== null">
      <view class="result-ring-wrap">
        <canvas canvas-id="bfRing" id="bfRing" class="ring-canvas"></canvas>
        <view class="ring-center">
          <text class="bf-num">{{ bodyFat }}%</text>
          <text class="bf-label">体脂率</text>
        </view>
      </view>
      <view class="bf-category">
        <text class="cat-text" :class="categoryClass">{{ categoryText }}</text>
      </view>
      <view class="bf-stats">
        <view class="stat-item">
          <text class="stat-val">{{ fatMass }}kg</text>
          <text class="stat-name">脂肪重量</text>
        </view>
        <view class="stat-divider"></view>
        <view class="stat-item">
          <text class="stat-val">{{ leanMass }}kg</text>
          <text class="stat-name">去脂体重</text>
        </view>
        <view class="stat-divider"></view>
        <view class="stat-item">
          <text class="stat-val">{{ bmi }}</text>
          <text class="stat-name">BMI</text>
        </view>
      </view>
    </view>

    <!-- Input Card -->
    <view class="input-card animate-fade-in-up delay-2">
      <text class="card-title">测量数据 (cm)</text>

      <view class="input-row">
        <text class="input-label">性别</text>
        <view class="gender-btns">
          <view class="gender-btn" :class="{ active: gender === 'male' }" @click="gender = 'male'">
            <text>男</text>
          </view>
          <view class="gender-btn" :class="{ active: gender === 'female' }" @click="gender = 'female'">
            <text>女</text>
          </view>
        </view>
      </view>

      <view class="input-row">
        <text class="input-label">身高</text>
        <input class="field-input" type="digit" v-model="height" placeholder="cm" />
      </view>

      <view class="input-row">
        <text class="input-label">体重</text>
        <input class="field-input" type="digit" v-model="weight" placeholder="kg" />
      </view>

      <view class="input-row">
        <text class="input-label">腰围</text>
        <input class="field-input" type="digit" v-model="waist" placeholder="cm" />
      </view>

      <view class="input-row">
        <text class="input-label">颈围</text>
        <input class="field-input" type="digit" v-model="neck" placeholder="cm" />
      </view>

      <view class="input-row" v-if="gender === 'female'">
        <text class="input-label">臀围</text>
        <input class="field-input" type="digit" v-model="hip" placeholder="cm" />
      </view>

      <button class="calc-btn" @click="calculate">计算体脂率</button>
    </view>

    <!-- Reference Card -->
    <view class="ref-card animate-fade-in-up delay-3">
      <text class="card-title">体脂率参考范围</text>
      <view class="ref-table">
        <view class="ref-row header">
          <text class="ref-col">分类</text>
          <text class="ref-col">男性</text>
          <text class="ref-col">女性</text>
        </view>
        <view class="ref-row" v-for="r in refData" :key="r.label">
          <text class="ref-col">{{ r.label }}</text>
          <text class="ref-col">{{ r.male }}</text>
          <text class="ref-col">{{ r.female }}</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted, getCurrentInstance } from 'vue'
import { useUserStore } from '@/store/user'
import { useThemeStore } from '@/store/theme'
import { updateProfile } from '@/api/user'
import { calcBMI } from '@/utils/calc'

const userStore = useUserStore()
const themeStore = useThemeStore()
const gender = ref('male')
const height = ref('')
const weight = ref('')
const waist = ref('')
const neck = ref('')
const hip = ref('')
const bodyFat = ref(null)

const refData = [
  { label: '必需脂肪', male: '2-5%', female: '10-13%' },
  { label: '运动员', male: '6-13%', female: '14-20%' },
  { label: '健身', male: '14-17%', female: '21-24%' },
  { label: '普通', male: '18-24%', female: '25-31%' },
  { label: '肥胖', male: '25%+', female: '32%+' }
]

const bmi = computed(() => calcBMI(parseFloat(weight.value), parseFloat(height.value)))

const fatMass = computed(() => {
  if (bodyFat.value === null || !weight.value) return '--'
  return ((bodyFat.value / 100) * parseFloat(weight.value)).toFixed(1)
})

const leanMass = computed(() => {
  if (bodyFat.value === null || !weight.value) return '--'
  return ((1 - bodyFat.value / 100) * parseFloat(weight.value)).toFixed(1)
})

const categoryText = computed(() => {
  if (bodyFat.value === null) return ''
  const bf = bodyFat.value
  const isMale = gender.value === 'male'
  if (isMale) {
    if (bf < 6) return '必需脂肪'
    if (bf < 14) return '运动员水平'
    if (bf < 18) return '健身水平'
    if (bf < 25) return '普通水平'
    return '偏高'
  } else {
    if (bf < 14) return '必需脂肪'
    if (bf < 21) return '运动员水平'
    if (bf < 25) return '健身水平'
    if (bf < 32) return '普通水平'
    return '偏高'
  }
})

const categoryClass = computed(() => {
  if (bodyFat.value === null) return ''
  const bf = bodyFat.value
  const isMale = gender.value === 'male'
  const threshold = isMale ? 25 : 32
  if (bf >= threshold) return 'cat-danger'
  const low = isMale ? 18 : 25
  if (bf >= low) return 'cat-warn'
  return 'cat-good'
})

onMounted(() => {
  const u = userStore.userInfo
  if (u) {
    gender.value = u.gender || 'male'
    height.value = u.height || ''
    weight.value = u.currentWeight || ''
    if (u.waist) waist.value = u.waist
    if (u.neck) neck.value = u.neck
    if (u.hip) hip.value = u.hip
  }
})

function calculate() {
  const h = parseFloat(height.value)
  const w = parseFloat(waist.value)
  const n = parseFloat(neck.value)

  if (!h || !w || !n) {
    uni.showToast({ title: '请填写身高、腰围、颈围', icon: 'none' })
    return
  }

  let bf
  if (gender.value === 'male') {
    // Navy formula for male
    bf = 495 / (1.0324 - 0.19077 * Math.log10(w - n) + 0.15456 * Math.log10(h)) - 450
  } else {
    const hp = parseFloat(hip.value)
    if (!hp) {
      uni.showToast({ title: '女性需填写臀围', icon: 'none' })
      return
    }
    // Navy formula for female
    bf = 495 / (1.29579 - 0.35004 * Math.log10(w + hp - n) + 0.22100 * Math.log10(h)) - 450
  }

  bodyFat.value = Math.max(0, bf).toFixed(1)

  // Save measurements
  updateProfile({
    waist: parseFloat(waist.value),
    neck: parseFloat(neck.value),
    hip: hip.value ? parseFloat(hip.value) : undefined,
    bodyFat: parseFloat(bodyFat.value)
  })

  drawRing()
}

function drawRing() {
  const ctx = wx.createCanvasContext('bfRing', getCurrentInstance())
  const size = 180
  const cx = size / 2
  const cy = size / 2
  const radius = 72
  const lineWidth = 10

  ctx.clearRect(0, 0, size, size)

  // Background arc (270 degrees)
  const startAngle = Math.PI * 0.75
  const endAngle = Math.PI * 2.25
  ctx.beginPath()
  ctx.arc(cx, cy, radius, startAngle, endAngle)
  ctx.setStrokeStyle('rgba(255, 255, 255, 0.08)')
  ctx.setLineWidth(lineWidth)
  ctx.setLineCap('round')
  ctx.stroke()

  // Progress arc
  const maxBf = gender.value === 'male' ? 40 : 45
  const percent = Math.min(parseFloat(bodyFat.value) / maxBf, 1)
  const progressAngle = startAngle + percent * (endAngle - startAngle)
  ctx.beginPath()
  ctx.arc(cx, cy, radius, startAngle, progressAngle)
  ctx.setStrokeStyle('rgba(255, 255, 255, 0.85)')
  ctx.setLineWidth(lineWidth)
  ctx.setLineCap('round')
  ctx.stroke()

  ctx.draw()
}

function goBack() {
  uni.navigateBack()
}
</script>

<style lang="scss" scoped>
.bf-page { @extend %page-container; }
.bf-header { margin-bottom: 24rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }
.header-sub { font-size: $font-caption; color: $text-muted; margin-top: 8rpx; display: block; }

.result-card {
  @extend %card-glow;
  margin-bottom: $card-gap;
  display: flex;
  flex-direction: column;
  align-items: center;
}
.result-ring-wrap {
  position: relative;
  width: 180px;
  height: 180px;
}
.ring-canvas { width: 180px; height: 180px; }
.ring-center {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  text-align: center;
}
.bf-num {
  font-size: 56rpx;
  font-weight: 800;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.bf-label { font-size: $font-caption; color: $text-muted; display: block; }
.bf-category { margin: 16rpx 0; }
.cat-text { font-size: $font-body; font-weight: 600; padding: 8rpx 24rpx; border-radius: 20rpx; }
.cat-good { color: #81C784; background: rgba(129, 199, 132, 0.12); }
.cat-warn { color: #FFD54F; background: rgba(255, 213, 79, 0.12); }
.cat-danger { color: #FF8A65; background: rgba(255, 138, 101, 0.12); }
.bf-stats {
  display: flex;
  align-items: center;
  justify-content: space-around;
  width: 100%;
  padding-top: 20rpx;
  border-top: 1rpx solid rgba(255, 255, 255, 0.06);
}
.stat-item { text-align: center; }
.stat-val {
  font-size: 36rpx;
  font-weight: 700;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  display: block;
}
.stat-name { font-size: 20rpx; color: $text-muted; display: block; margin-top: 4rpx; }
.stat-divider { width: 1rpx; height: 48rpx; background: rgba(255, 255, 255, 0.06); }

.input-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
}
.card-title { font-size: $font-body; font-weight: 600; color: $text-primary; display: block; margin-bottom: 24rpx; }
.input-row {
  display: flex;
  align-items: center;
  gap: 16rpx;
  margin-bottom: 20rpx;
}
.input-label { font-size: $font-body; color: $text-secondary; min-width: 80rpx; }
.field-input {
  flex: 1;
  height: 80rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 16rpx;
  padding: 0 24rpx;
  color: $text-primary;
  font-size: $font-body;
}
.gender-btns { display: flex; gap: 12rpx; }
.gender-btn {
  padding: 14rpx 40rpx;
  border-radius: 32rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  font-size: $font-body;
  color: $text-secondary;
  transition: all 0.3s ease;
}
.gender-btn.active {
  background: $gradient-accent;
  color: $bg-primary;
  font-weight: 600;
  border-color: transparent;
}
.calc-btn {
  width: 100%;
  height: 88rpx;
  background: $gradient-accent;
  color: $bg-primary;
  font-size: $font-body;
  font-weight: 700;
  border-radius: 44rpx;
  margin-top: 16rpx;
  box-shadow: 0 8rpx 32rpx rgba(255, 255, 255, 0.15);
}
.calc-btn:active { transform: scale(0.97); }

.ref-card {
  @extend %card-glow;
  margin-bottom: $card-gap;
}
.ref-table { display: flex; flex-direction: column; }
.ref-row {
  display: flex;
  padding: 16rpx 0;
  border-bottom: 1rpx solid rgba(255, 255, 255, 0.04);
}
.ref-row.header { border-bottom: 1rpx solid rgba(255, 255, 255, 0.08); }
.ref-col { flex: 1; font-size: $font-caption; color: $text-secondary; text-align: center; }
.ref-row.header .ref-col { color: $text-primary; font-weight: 600; }
</style>

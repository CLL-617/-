<template>
  <view class="meal-card" @click="$emit('click')">
    <view class="meal-header">
      <view class="meal-left">
        <text class="meal-icon">{{ icon }}</text>
        <text class="meal-name">{{ name }}</text>
      </view>
      <view class="meal-right">
        <text class="meal-cal">{{ totalCal }} kcal</text>
      </view>
    </view>
    <view class="meal-body" v-if="foods.length">
      <view class="food-item" v-for="(f, i) in foods" :key="i" @longpress="onLongPress(i)">
        <text class="food-name">{{ f.name }}</text>
        <text class="food-amount">{{ f.amount }}{{ f.unit }}</text>
        <text class="food-cal">{{ f.calories }}kcal</text>
      </view>
    </view>
    <view class="meal-empty" v-else>
      <text class="meal-empty-text">点击添加食物</text>
    </view>
  </view>
</template>

<script setup>
const props = defineProps({
  icon: { type: String, default: '' },
  name: { type: String, default: '' },
  totalCal: { type: Number, default: 0 },
  foods: { type: Array, default: () => [] },
  recordId: { type: String, default: '' }
})
const emit = defineEmits(['click', 'delete'])

function onLongPress(index) {
  if (props.recordId) {
    emit('delete', { recordId: props.recordId, foodIndex: index })
  }
}
</script>

<style lang="scss" scoped>
.meal-card {
  @extend %card-gradient;
  margin-bottom: $card-gap;
  transition: all 0.3s ease;
}
.meal-card:active {
  transform: scale(0.98);
}
.meal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.meal-left {
  display: flex;
  align-items: center;
  gap: 16rpx;
}
.meal-icon {
  font-size: 40rpx;
  width: 56rpx;
  height: 56rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 16rpx;
}
.meal-name { font-size: $font-body; font-weight: 600; color: $text-primary; }
.meal-cal {
  font-size: $font-body;
  font-weight: 700;
  background: $gradient-accent;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.meal-body { margin-top: 24rpx; }
.food-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16rpx 0;
  border-bottom: 1rpx solid rgba(255, 255, 255, 0.04);
  transition: background 0.2s;
}
.food-item:last-child { border-bottom: none; }
.food-item:active { background: rgba(255, 255, 255, 0.03); }
.food-name { font-size: $font-body; color: $text-primary; flex: 1; }
.food-amount { font-size: $font-caption; color: $text-secondary; margin-right: 24rpx; }
.food-cal { font-size: $font-caption; color: $text-muted; }
.meal-empty { margin-top: 24rpx; }
.meal-empty-text { font-size: $font-caption; color: $text-muted; }
</style>

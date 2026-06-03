<template>
  <view class="plan-page" :style="themeStore.pageStyle">
    <view class="plan-header animate-fade-in-up">
      <view class="header-row">
        <text class="back-btn" @click="goBack">←</text>
        <text class="page-title">饮食计划</text>
      </view>
    </view>

    <!-- Templates -->
    <view class="section-title animate-fade-in-up delay-1">
      <text class="section-text">推荐模板</text>
    </view>
    <view class="template-list animate-fade-in-up delay-1">
      <view class="tpl-card" v-for="t in templates" :key="t.id" @click="applyTemplate(t)">
        <view class="tpl-top">
          <text class="tpl-icon">{{ t.icon }}</text>
          <text class="tpl-name">{{ t.name }}</text>
        </view>
        <text class="tpl-desc">{{ t.desc }}</text>
        <view class="tpl-stats">
          <text class="tpl-stat">{{ t.totalCal }} kcal</text>
          <text class="tpl-stat">{{ t.meals.length }} 餐</text>
        </view>
      </view>
    </view>

    <!-- My Plans -->
    <view class="section-title animate-fade-in-up delay-2">
      <text class="section-text">我的计划</text>
      <view class="add-plan-btn" @click="showEditor = true">
        <text class="add-plan-text">+ 新建</text>
      </view>
    </view>
    <view class="my-plans animate-fade-in-up delay-2">
      <view class="my-card" v-for="p in myPlans" :key="p._id">
        <view class="my-top" @click="previewPlan(p)">
          <text class="my-name">{{ p.name }}</text>
          <text class="my-meals">{{ p.meals.length }} 餐</text>
        </view>
        <view class="my-foods">
          <text class="my-food" v-for="(m, i) in p.meals" :key="i">{{ m.mealType }}: {{ m.foods.map(f => f.name).join('、') }}</text>
        </view>
        <view class="my-actions">
          <view class="my-btn apply" @click="applyMyPlan(p)">
            <text>应用</text>
          </view>
          <view class="my-btn del" @click="removePlan(p._id)">
            <text>删除</text>
          </view>
        </view>
      </view>
      <view class="empty-state" v-if="!myPlans.length">
        <text class="empty-text">还没有自定义计划，点击"新建"创建</text>
      </view>
    </view>

    <!-- Plan Editor Modal -->
    <view class="modal-mask" v-if="showEditor" @click="showEditor = false">
      <view class="modal-content editor-modal" @click.stop>
        <text class="modal-title">新建饮食计划</text>
        <view class="editor-field">
          <text class="field-label">计划名称</text>
          <input class="field-input" v-model="editorName" placeholder="如：减脂周一计划" />
        </view>

        <view class="editor-meals">
          <view class="editor-meal" v-for="(m, mi) in editorMeals" :key="mi">
            <view class="em-header">
              <text class="em-type">{{ m.mealType }}</text>
              <text class="em-remove" @click="editorMeals.splice(mi, 1)">✕</text>
            </view>
            <view class="em-foods">
              <view class="em-food" v-for="(f, fi) in m.foods" :key="fi">
                <text class="ef-name">{{ f.name }}</text>
                <text class="ef-cal">{{ f.calories }}kcal</text>
                <text class="ef-del" @click="m.foods.splice(fi, 1)">✕</text>
              </view>
            </view>
            <view class="em-add" @click="pickFood(mi)">
              <text>+ 添加食物</text>
            </view>
          </view>
        </view>

        <view class="em-add-meal" @click="addMealSlot">
          <text>+ 添加餐次</text>
        </view>

        <view class="modal-btns">
          <view class="modal-btn cancel" @click="showEditor = false">
            <text>取消</text>
          </view>
          <view class="modal-btn confirm" @click="savePlan">
            <text>保存</text>
          </view>
        </view>
      </view>
    </view>

    <!-- Food Picker Modal -->
    <view class="modal-mask" v-if="showFoodPicker" @click="showFoodPicker = false">
      <view class="modal-content picker-modal" @click.stop>
        <text class="modal-title">选择食物</text>
        <view class="picker-search">
          <input class="picker-input" v-model="pickerKeyword" placeholder="搜索食物" @confirm="searchPicker" />
        </view>
        <scroll-view scroll-y class="picker-list">
          <view class="picker-item" v-for="f in pickerFoods" :key="f._id" @click="selectFood(f)">
            <text class="pi-name">{{ f.name }}</text>
            <text class="pi-cal">{{ f.calories }}kcal/100g</text>
          </view>
        </scroll-view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getToday } from '@/utils/date'
import { searchFood, getDietPlans, saveDietPlan, deleteDietPlan, addDietFood } from '@/api/diet'
import { useThemeStore } from '@/store/theme'

const themeStore = useThemeStore()
const myPlans = ref([])
const showEditor = ref(false)
const editorName = ref('')
const editorMeals = ref([])
const showFoodPicker = ref(false)
const pickerKeyword = ref('')
const pickerFoods = ref([])
const pickerMealIdx = ref(0)

const templates = [
  {
    id: 'fat-loss',
    icon: '🔥',
    name: '减脂计划',
    desc: '低碳高蛋白，控制总热量',
    totalCal: 1500,
    meals: [
      { mealType: '早餐', foods: [{ name: '鸡蛋', calories: 144, protein: 13, carbs: 1, fat: 10 }, { name: '全麦面包', calories: 247, protein: 9, carbs: 41, fat: 3 }] },
      { mealType: '午餐', foods: [{ name: '鸡胸肉', calories: 133, protein: 31, carbs: 0, fat: 1 }, { name: '西兰花', calories: 34, protein: 4, carbs: 4, fat: 0 }, { name: '糙米饭', calories: 111, protein: 3, carbs: 23, fat: 1 }] },
      { mealType: '晚餐', foods: [{ name: '三文鱼', calories: 208, protein: 20, carbs: 0, fat: 13 }, { name: '生菜沙拉', calories: 15, protein: 1, carbs: 2, fat: 0 }] }
    ]
  },
  {
    id: 'muscle-gain',
    icon: '💪',
    name: '增肌计划',
    desc: '高蛋白高碳水，充足热量',
    totalCal: 2500,
    meals: [
      { mealType: '早餐', foods: [{ name: '燕麦', calories: 389, protein: 17, carbs: 66, fat: 7 }, { name: '鸡蛋', calories: 144, protein: 13, carbs: 1, fat: 10 }, { name: '牛奶', calories: 42, protein: 3, carbs: 5, fat: 1 }] },
      { mealType: '午餐', foods: [{ name: '牛肉', calories: 250, protein: 26, carbs: 0, fat: 15 }, { name: '米饭', calories: 130, protein: 3, carbs: 28, fat: 0 }, { name: '土豆', calories: 77, protein: 2, carbs: 17, fat: 0 }] },
      { mealType: '晚餐', foods: [{ name: '鸡胸肉', calories: 133, protein: 31, carbs: 0, fat: 1 }, { name: '意面', calories: 131, protein: 5, carbs: 25, fat: 1 }, { name: '香蕉', calories: 89, protein: 1, carbs: 23, fat: 0 }] },
      { mealType: '加餐', foods: [{ name: '蛋白粉', calories: 120, protein: 24, carbs: 3, fat: 1 }, { name: '坚果', calories: 607, protein: 20, carbs: 16, fat: 54 }] }
    ]
  },
  {
    id: 'balanced',
    icon: '⚖️',
    name: '均衡饮食',
    desc: '营养均衡，适合日常维持',
    totalCal: 2000,
    meals: [
      { mealType: '早餐', foods: [{ name: '鸡蛋', calories: 144, protein: 13, carbs: 1, fat: 10 }, { name: '全麦面包', calories: 247, protein: 9, carbs: 41, fat: 3 }, { name: '牛奶', calories: 42, protein: 3, carbs: 5, fat: 1 }] },
      { mealType: '午餐', foods: [{ name: '鸡胸肉', calories: 133, protein: 31, carbs: 0, fat: 1 }, { name: '米饭', calories: 130, protein: 3, carbs: 28, fat: 0 }, { name: '青菜', calories: 20, protein: 2, carbs: 2, fat: 0 }] },
      { mealType: '晚餐', foods: [{ name: '鱼肉', calories: 96, protein: 18, carbs: 0, fat: 2 }, { name: '红薯', calories: 86, protein: 2, carbs: 20, fat: 0 }, { name: '蔬菜汤', calories: 30, protein: 1, carbs: 5, fat: 0 }] }
    ]
  }
]

onMounted(async () => {
  await loadMyPlans()
})

async function loadMyPlans() {
  const res = await getDietPlans()
  if (res?.data) myPlans.value = res.data
}

function applyTemplate(t) {
  uni.showModal({
    title: '应用模板',
    content: `确定要将"${t.name}"应用到今天的饮食记录吗？`,
    success: async (res) => {
      if (!res.confirm) return
      const today = getToday()
      for (const meal of t.meals) {
        for (const food of meal.foods) {
          await addDietFood(today, meal.mealType, food)
        }
      }
      uni.showToast({ title: '已应用', icon: 'success' })
    }
  })
}

function applyMyPlan(p) {
  uni.showModal({
    title: '应用计划',
    content: `确定要将"${p.name}"应用到今天吗？`,
    success: async (res) => {
      if (!res.confirm) return
      const today = getToday()
      for (const meal of p.meals) {
        for (const food of meal.foods) {
          await addDietFood(today, meal.mealType, food)
        }
      }
      uni.showToast({ title: '已应用', icon: 'success' })
    }
  })
}

async function removePlan(id) {
  uni.showModal({
    title: '删除计划',
    content: '确定要删除这个计划吗？',
    success: async (res) => {
      if (!res.confirm) return
      await deleteDietPlan(id)
      await loadMyPlans()
      uni.showToast({ title: '已删除', icon: 'success' })
    }
  })
}

function addMealSlot() {
  const types = ['早餐', '午餐', '晚餐', '加餐', '夜宵']
  const used = editorMeals.value.map(m => m.mealType)
  const available = types.filter(t => !used.includes(t))
  if (!available.length) {
    uni.showToast({ title: '已达最大餐次', icon: 'none' })
    return
  }
  uni.showActionSheet({
    itemList: available,
    success: (res) => {
      editorMeals.value.push({ mealType: available[res.tapIndex], foods: [] })
    }
  })
}

function pickFood(mealIdx) {
  pickerMealIdx.value = mealIdx
  pickerKeyword.value = ''
  pickerFoods.value = []
  showFoodPicker.value = true
  loadPickerFoods()
}

async function loadPickerFoods() {
  const res = await searchFood('')
  if (res?.data) pickerFoods.value = res.data
}

async function searchPicker() {
  const res = await searchFood(pickerKeyword.value)
  if (res?.data) pickerFoods.value = res.data
}

function selectFood(f) {
  editorMeals.value[pickerMealIdx.value].foods.push({
    name: f.name,
    calories: f.calories || 0,
    protein: f.protein || 0,
    carbs: f.carbs || 0,
    fat: f.fat || 0
  })
  showFoodPicker.value = false
}

async function savePlan() {
  if (!editorName.value.trim()) {
    uni.showToast({ title: '请输入计划名称', icon: 'none' })
    return
  }
  if (!editorMeals.value.length || !editorMeals.value.some(m => m.foods.length)) {
    uni.showToast({ title: '请添加至少一餐', icon: 'none' })
    return
  }
  await saveDietPlan(editorName.value.trim(), editorMeals.value)
  showEditor.value = false
  editorName.value = ''
  editorMeals.value = []
  await loadMyPlans()
  uni.showToast({ title: '保存成功', icon: 'success' })
}

function previewPlan(p) {
  const lines = p.meals.map(m => `${m.mealType}: ${m.foods.map(f => f.name).join('、')}`)
  uni.showModal({ title: p.name, content: lines.join('\n'), showCancel: false })
}

function goBack() { uni.navigateBack() }
</script>

<style lang="scss" scoped>
.plan-page { @extend %page-container; }
.plan-header { margin-bottom: 24rpx; }
.header-row { display: flex; align-items: center; gap: 16rpx; }
.back-btn { font-size: 40rpx; color: $text-primary; padding: 8rpx 16rpx; }
.page-title { font-size: $font-title; font-weight: 700; color: $text-primary; }

.section-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}
.section-text { font-size: $font-body; font-weight: 600; color: $text-primary; }
.add-plan-btn {
  padding: 10rpx 24rpx;
  background: rgba(255, 255, 255, 0.06);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 24rpx;
  transition: all 0.3s ease;
}
.add-plan-btn:active { background: rgba(255, 255, 255, 0.12); }
.add-plan-text { font-size: $font-caption; color: $text-primary; }

.template-list {
  display: flex;
  gap: 16rpx;
  overflow-x: auto;
  margin-bottom: 32rpx;
  padding-bottom: 8rpx;
}
.tpl-card {
  min-width: 280rpx;
  @extend %card-glow;
  margin-bottom: 0;
  flex-shrink: 0;
}
.tpl-top { display: flex; align-items: center; gap: 12rpx; margin-bottom: 12rpx; }
.tpl-icon { font-size: 36rpx; }
.tpl-name { font-size: $font-body; font-weight: 600; color: $text-primary; }
.tpl-desc { font-size: $font-caption; color: $text-muted; display: block; margin-bottom: 12rpx; }
.tpl-stats { display: flex; gap: 16rpx; }
.tpl-stat { font-size: $font-caption; color: $text-secondary; }

.my-plans { display: flex; flex-direction: column; gap: 16rpx; }
.my-card {
  @extend %card-gradient;
  margin-bottom: 0;
}
.my-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12rpx; }
.my-name { font-size: $font-body; font-weight: 600; color: $text-primary; }
.my-meals { font-size: $font-caption; color: $text-muted; }
.my-foods { display: flex; flex-direction: column; gap: 6rpx; margin-bottom: 16rpx; }
.my-food { font-size: $font-caption; color: $text-secondary; }
.my-actions { display: flex; gap: 16rpx; justify-content: flex-end; }
.my-btn {
  padding: 10rpx 28rpx;
  border-radius: 24rpx;
  font-size: $font-caption;
  transition: all 0.3s ease;
}
.my-btn:active { transform: scale(0.95); }
.my-btn.apply {
  background: $gradient-accent;
  color: $bg-primary;
  font-weight: 600;
}
.my-btn.del {
  background: rgba(255, 112, 67, 0.12);
  color: #FF7043;
}

.empty-state { padding: 48rpx 0; text-align: center; }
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
  max-height: 80vh;
  background: rgba(18, 22, 36, 0.95);
  backdrop-filter: blur(20px);
  border: 1rpx solid rgba(255, 255, 255, 0.08);
  border-radius: 32rpx;
  padding: 40rpx;
  box-shadow: 0 20rpx 60rpx rgba(0, 0, 0, 0.5);
  overflow-y: auto;
}
.modal-title {
  font-size: $font-title;
  font-weight: 700;
  color: $text-primary;
  display: block;
  margin-bottom: 32rpx;
  text-align: center;
}
.modal-btns { display: flex; gap: 24rpx; margin-top: 32rpx; }
.modal-btn {
  flex: 1;
  height: 80rpx;
  border-radius: 40rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: $font-body;
  transition: all 0.3s ease;
}
.modal-btn:active { transform: scale(0.95); }
.modal-btn.cancel {
  background: rgba(255, 255, 255, 0.06);
  color: $text-primary;
  border: 1rpx solid rgba(255, 255, 255, 0.08);
}
.modal-btn.confirm {
  background: $gradient-accent;
  color: $bg-primary;
  font-weight: 700;
}

.editor-field { margin-bottom: 24rpx; }
.field-label { font-size: $font-caption; color: $text-secondary; display: block; margin-bottom: 8rpx; }
.field-input {
  height: 80rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 16rpx;
  padding: 0 24rpx;
  color: $text-primary;
  font-size: $font-body;
}
.editor-meals { display: flex; flex-direction: column; gap: 20rpx; margin-bottom: 20rpx; }
.editor-meal {
  background: rgba(255, 255, 255, 0.03);
  border-radius: 16rpx;
  padding: 20rpx;
}
.em-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12rpx; }
.em-type { font-size: $font-body; font-weight: 600; color: $text-primary; }
.em-remove { font-size: 24rpx; color: $text-muted; padding: 8rpx; }
.em-foods { display: flex; flex-direction: column; gap: 8rpx; margin-bottom: 12rpx; }
.em-food { display: flex; align-items: center; gap: 12rpx; padding: 8rpx 12rpx; background: rgba(255, 255, 255, 0.03); border-radius: 8rpx; }
.ef-name { flex: 1; font-size: $font-caption; color: $text-primary; }
.ef-cal { font-size: 20rpx; color: $text-muted; }
.ef-del { font-size: 20rpx; color: $text-muted; padding: 4rpx 8rpx; }
.em-add {
  text-align: center;
  padding: 12rpx;
  font-size: $font-caption;
  color: $accent;
  background: rgba(255, 255, 255, 0.04);
  border-radius: 8rpx;
}
.em-add-meal {
  text-align: center;
  padding: 20rpx;
  font-size: $font-body;
  color: $accent;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx dashed rgba(255, 255, 255, 0.1);
  border-radius: 16rpx;
  margin-bottom: 12rpx;
}

.picker-modal { height: 60vh; display: flex; flex-direction: column; }
.picker-search { margin-bottom: 20rpx; }
.picker-input {
  height: 72rpx;
  background: rgba(255, 255, 255, 0.04);
  border: 1rpx solid rgba(255, 255, 255, 0.06);
  border-radius: 36rpx;
  padding: 0 24rpx;
  color: $text-primary;
  font-size: $font-body;
}
.picker-list { flex: 1; }
.picker-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20rpx 16rpx;
  border-bottom: 1rpx solid rgba(255, 255, 255, 0.04);
  transition: background 0.2s;
}
.picker-item:active { background: rgba(255, 255, 255, 0.05); }
.pi-name { font-size: $font-body; color: $text-primary; }
.pi-cal { font-size: $font-caption; color: $text-muted; }
</style>

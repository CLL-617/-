import { defineStore } from 'pinia'
import { getDietRecords, getDailySummary, removeDietFood } from '@/api/diet'
import { updateProfile } from '@/api/user'
import { getToday } from '@/utils/date'

export const useDietStore = defineStore('diet', {
  state: () => ({
    currentDate: getToday(),
    records: [],
    dailySummary: { calories: 0, protein: 0, carbs: 0, fat: 0 },
    targets: { calories: 2000, protein: 150, carbs: 250, fat: 65 }
  }),
  actions: {
    async fetchRecords(date) {
      this.currentDate = date || getToday()
      const res = await getDietRecords(this.currentDate)
      this.records = res?.data || []
    },
    async fetchSummary(date) {
      const res = await getDailySummary(date || this.currentDate)
      if (res?.data) {
        this.dailySummary = res.data
      }
    },
    async removeFood(recordId, foodIndex) {
      await removeDietFood(recordId, foodIndex)
      await this.fetchRecords()
      await this.fetchSummary()
    },
    loadTargets(userInfo) {
      if (userInfo?.dietCalories) {
        this.targets = {
          calories: userInfo.dietCalories || 2000,
          protein: userInfo.dietProtein || 150,
          carbs: userInfo.dietCarbs || 250,
          fat: userInfo.dietFat || 65
        }
      }
    },
    async saveTargets(targets) {
      this.targets = { ...this.targets, ...targets }
      try {
        await updateProfile({
          dietCalories: this.targets.calories,
          dietProtein: this.targets.protein,
          dietCarbs: this.targets.carbs,
          dietFat: this.targets.fat
        })
      } catch (e) {
        console.error('保存饮食目标失败:', e)
      }
    }
  }
})

import { defineStore } from 'pinia'
import { getTrainingList, getTrainingDetail } from '@/api/training'

export const useTrainingStore = defineStore('training', {
  state: () => ({
    category: 'all',
    plans: [],
    currentPlan: null
  }),
  actions: {
    async fetchPlans(category = 'all') {
      this.category = category
      const res = await getTrainingList(category)
      this.plans = res?.data || []
    },
    async fetchPlanDetail(planId) {
      const res = await getTrainingDetail(planId)
      this.currentPlan = res?.data || null
    }
  }
})

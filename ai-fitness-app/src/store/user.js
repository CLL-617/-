import { defineStore } from 'pinia'
import { getProfile } from '@/api/user'
import { calcBMI } from '@/utils/calc'
import { getUserInfo, setUserInfo, clearStorage } from '@/utils/storage'

export const useUserStore = defineStore('user', {
  state: () => ({
    userInfo: getUserInfo(),
    isLoggedIn: !!getUserInfo()
  }),
  getters: {
    bmi(state) {
      if (!state.userInfo) return 0
      return calcBMI(state.userInfo.currentWeight, state.userInfo.height)
    },
    weightDiff(state) {
      if (!state.userInfo) return 0
      return +(state.userInfo.currentWeight - state.userInfo.targetWeight).toFixed(1)
    }
  },
  actions: {
    async fetchProfile() {
      const res = await getProfile()
      if (res && res.data) {
        this.userInfo = res.data
        this.isLoggedIn = true
        setUserInfo(res.data)
      }
    },
    setUser(info) {
      this.userInfo = info
      this.isLoggedIn = true
      setUserInfo(info)
    },
    logout() {
      this.userInfo = null
      this.isLoggedIn = false
      clearStorage()
    }
  }
})

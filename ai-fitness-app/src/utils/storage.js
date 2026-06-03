const TOKEN_KEY = 'fitness_token'
const USER_KEY = 'fitness_user'

export function getToken() {
  return uni.getStorageSync(TOKEN_KEY) || ''
}

export function setToken(token) {
  uni.setStorageSync(TOKEN_KEY, token)
}

export function getUserInfo() {
  return uni.getStorageSync(USER_KEY) || null
}

export function setUserInfo(info) {
  uni.setStorageSync(USER_KEY, info)
}

export function clearStorage() {
  uni.removeStorageSync(TOKEN_KEY)
  uni.removeStorageSync(USER_KEY)
}

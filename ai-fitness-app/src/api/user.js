export function login(userInfo) {
  return wx.cloud.callFunction({
    name: 'user',
    data: { action: 'login', userInfo }
  }).then(res => res.result)
}

export function getProfile() {
  return wx.cloud.callFunction({
    name: 'user',
    data: { action: 'getProfile' }
  }).then(res => res.result)
}

export function updateProfile(data) {
  return wx.cloud.callFunction({
    name: 'user',
    data: { action: 'updateProfile', ...data }
  }).then(res => res.result)
}

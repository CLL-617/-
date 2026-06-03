export function checkin(data) {
  return wx.cloud.callFunction({
    name: 'checkin',
    data: { action: 'checkin', ...data }
  }).then(res => res.result)
}

export function getCheckinHistory(month) {
  return wx.cloud.callFunction({
    name: 'checkin',
    data: { action: 'getHistory', month }
  }).then(res => res.result)
}

export function getCheckinStats() {
  return wx.cloud.callFunction({
    name: 'checkin',
    data: { action: 'getStats' }
  }).then(res => res.result)
}

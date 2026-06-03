export function saveWorkoutLog(data) {
  return wx.cloud.callFunction({
    name: 'training',
    data: { action: 'saveLog', ...data }
  }).then(res => res.result)
}

export function getWorkoutLogs(page = 1, pageSize = 20) {
  return wx.cloud.callFunction({
    name: 'training',
    data: { action: 'getLogs', page, pageSize }
  }).then(res => res.result)
}

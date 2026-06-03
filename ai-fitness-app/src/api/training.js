export function getTrainingList(category = 'all') {
  return wx.cloud.callFunction({
    name: 'training',
    data: { action: 'getList', category }
  }).then(res => res.result)
}

export function getTrainingDetail(planId) {
  return wx.cloud.callFunction({
    name: 'training',
    data: { action: 'getDetail', planId }
  }).then(res => res.result)
}

export function seedTrainingPlans() {
  return wx.cloud.callFunction({
    name: 'training',
    data: { action: 'seedPlans' }
  }).then(res => res.result)
}

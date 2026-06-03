export function getDietRecords(date) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'getRecords', date }
  }).then(res => res.result)
}

export function addDietFood(date, mealType, food) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'addFood', date, mealType, food }
  }).then(res => res.result)
}

export function removeDietFood(recordId, foodIndex) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'removeFood', recordId, foodIndex }
  }).then(res => res.result)
}

export function searchFood(keyword) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'searchFood', keyword }
  }).then(res => res.result)
}

export function getDailySummary(date) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'getDailySummary', date }
  }).then(res => res.result)
}

export function addWater(date, amount) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'addWater', date, amount }
  }).then(res => res.result)
}

export function getWater(date) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'getWater', date }
  }).then(res => res.result)
}

export function getWaterHistory(days = 7) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'getWaterHistory', days }
  }).then(res => res.result)
}

export function getFoodCategories() {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'getFoodCategories' }
  }).then(res => res.result)
}

export function saveDietPlan(name, meals, isTemplate = false) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'savePlan', name, meals, isTemplate }
  }).then(res => res.result)
}

export function getDietPlans() {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'getPlans' }
  }).then(res => res.result)
}

export function deleteDietPlan(planId) {
  return wx.cloud.callFunction({
    name: 'diet',
    data: { action: 'deletePlan', planId }
  }).then(res => res.result)
}

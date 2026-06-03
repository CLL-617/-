const cloud = require('wx-server-sdk')
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV })
const db = cloud.database()
const _ = db.command

exports.main = async (event, context) => {
  const { OPENID } = cloud.getWXContext()
  const { action } = event

  if (action === 'getRecords') {
    const { date } = event
    const res = await db.collection('diet_records').where({ openid: OPENID, date }).get()
    return { code: 0, data: res.data }
  }

  if (action === 'addFood') {
    const { date, mealType, food } = event
    const existing = await db.collection('diet_records').where({ openid: OPENID, date, mealType }).get()
    if (existing.data.length > 0) {
      await db.collection('diet_records').doc(existing.data[0]._id).update({
        data: { foods: _.push(food), updatedAt: db.serverDate() }
      })
      return { code: 0 }
    }
    await db.collection('diet_records').add({
      data: { openid: OPENID, date, mealType, foods: [food], createdAt: db.serverDate() }
    })
    return { code: 0 }
  }

  if (action === 'removeFood') {
    const { recordId, foodIndex } = event
    const record = await db.collection('diet_records').doc(recordId).get()
    const foods = record.data.foods.filter((_, i) => i !== foodIndex)
    await db.collection('diet_records').doc(recordId).update({ data: { foods } })
    return { code: 0 }
  }

  if (action === 'searchFood') {
    const { keyword } = event
    const res = await db.collection('food_library').where({ name: RegExp(keyword, 'i') }).limit(20).get()
    return { code: 0, data: res.data }
  }

  if (action === 'getDailySummary') {
    const { date } = event
    const res = await db.collection('diet_records').where({ openid: OPENID, date }).get()
    let calories = 0, protein = 0, carbs = 0, fat = 0
    res.data.forEach(record => {
      (record.foods || []).forEach(f => {
        calories += f.calories || 0
        protein += f.protein || 0
        carbs += f.carbs || 0
        fat += f.fat || 0
      })
    })
    return { code: 0, data: { calories, protein, carbs, fat } }
  }

  return { code: -1, message: '未知操作' }
}

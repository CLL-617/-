const cloud = require('wx-server-sdk')
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV })
const db = cloud.database()
const _ = db.command

exports.main = async (event, context) => {
  const { OPENID } = cloud.getWXContext()
  const { action } = event

  if (action === 'checkin') {
    const { weight, exerciseMinutes, exerciseType, note, date } = event
    const existing = await db.collection('checkins').where({ openid: OPENID, date }).get()
    if (existing.data.length > 0) {
      return { code: -1, message: '今日已打卡' }
    }
    const res = await db.collection('checkins').add({
      data: { openid: OPENID, weight, exerciseMinutes, exerciseType, note, date, createdAt: db.serverDate() }
    })
    return { code: 0, data: res._id }
  }

  if (action === 'getHistory') {
    const { month } = event
    const res = await db.collection('checkins').where({ openid: OPENID, date: RegExp(`^${month}`) }).orderBy('date', 'desc').get()
    return { code: 0, data: res.data }
  }

  if (action === 'getStats') {
    const all = await db.collection('checkins').where({ openid: OPENID }).get()
    const totalDays = all.data.length
    const totalExercise = all.data.reduce((s, c) => s + (c.exerciseMinutes || 0), 0)
    return { code: 0, data: { totalDays, totalExercise } }
  }

  return { code: -1, message: '未知操作' }
}

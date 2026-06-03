const cloud = require('wx-server-sdk')
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV })
const db = cloud.database()

exports.main = async (event, context) => {
  const { OPENID } = cloud.getWXContext()
  const { action } = event

  if (action === 'login') {
    const { userInfo } = event
    const existing = await db.collection('users').where({ openid: OPENID }).get()
    if (existing.data.length > 0) {
      await db.collection('users').doc(existing.data[0]._id).update({ data: { userInfo, updatedAt: db.serverDate() } })
      return { code: 0, data: { ...existing.data[0], userInfo } }
    }
    const res = await db.collection('users').add({
      data: { openid: OPENID, userInfo, height: 170, currentWeight: 70, targetWeight: 65, createdAt: db.serverDate() }
    })
    return { code: 0, data: { _id: res._id, openid: OPENID, userInfo, height: 170, currentWeight: 70, targetWeight: 65 } }
  }

  if (action === 'getProfile') {
    const res = await db.collection('users').where({ openid: OPENID }).get()
    if (res.data.length > 0) return { code: 0, data: res.data[0] }
    return { code: 0, data: { nickName: '健身达人', height: 170, currentWeight: 70, targetWeight: 65 } }
  }

  if (action === 'updateProfile') {
    const { _id, ...updateData } = event
    const existing = await db.collection('users').where({ openid: OPENID }).get()
    if (existing.data.length > 0) {
      await db.collection('users').doc(existing.data[0]._id).update({ data: { ...updateData, updatedAt: db.serverDate() } })
      return { code: 0 }
    }
    return { code: -1, message: '用户不存在' }
  }

  return { code: -1, message: '未知操作' }
}

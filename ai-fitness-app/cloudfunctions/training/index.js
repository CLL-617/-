const cloud = require('wx-server-sdk')
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV })
const db = cloud.database()

const defaultPlans = [
  { _id: 'chest', name: '胸部训练', category: 'chest', icon: '💪', exercises: ['俯卧撑', '哑铃卧推', '飞鸟'], duration: 40 },
  { _id: 'back', name: '背部训练', category: 'back', icon: '🔙', exercises: ['引体向上', '划船', '下拉'], duration: 45 },
  { _id: 'leg', name: '腿部训练', category: 'leg', icon: '🦵', exercises: ['深蹲', '硬拉', '腿举'], duration: 50 },
  { _id: 'shoulder', name: '肩部训练', category: 'shoulder', icon: '🤷', exercises: ['推举', '侧平举', '面拉'], duration: 35 },
  { _id: 'hiit', name: 'HIIT燃脂', category: 'hiit', icon: '🔥', exercises: ['波比跳', '开合跳', '高抬腿'], duration: 30 }
]

exports.main = async (event, context) => {
  const { action, category } = event

  if (action === 'getList') {
    if (category && category !== 'all') {
      return { code: 0, data: defaultPlans.filter(p => p.category === category) }
    }
    return { code: 0, data: defaultPlans }
  }

  if (action === 'getDetail') {
    const { planId } = event
    const plan = defaultPlans.find(p => p._id === planId)
    if (plan) return { code: 0, data: plan }
    return { code: -1, message: '训练计划不存在' }
  }

  return { code: -1, message: '未知操作' }
}

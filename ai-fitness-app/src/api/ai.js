const db = wx.cloud.database()

export async function chatWithAI({ message, history = [], context = {} }) {
  return new Promise((resolve, reject) => {
    wx.cloud.callFunction({
      name: 'ai',
      data: {
        action: 'chat',
        message,
        history,
        context
      },
      success: (res) => resolve(res.result),
      fail: (err) => reject(err)
    })
  })
}

export async function getAIDietAdvice(params) {
  return new Promise((resolve, reject) => {
    wx.cloud.callFunction({
      name: 'ai',
      data: {
        action: 'diet_advice',
        ...params
      },
      success: (res) => resolve(res.result),
      fail: (err) => reject(err)
    })
  })
}

export async function getAITrainingPlan(params) {
  return new Promise((resolve, reject) => {
    wx.cloud.callFunction({
      name: 'ai',
      data: {
        action: 'training_plan',
        ...params
      },
      success: (res) => resolve(res.result),
      fail: (err) => reject(err)
    })
  })
}

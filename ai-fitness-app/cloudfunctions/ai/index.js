const cloud = require('wx-server-sdk')
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV })

const db = cloud.database()

// ========== API 配置 ==========
// 在云开发控制台设置以下环境变量：
// AI_API_PROVIDER: "mimo" 或 "deepseek"（默认 mimo）
// AI_API_KEY: 你的 API Key
// AI_API_URL: 自定义 API 地址（可选）

const PROVIDERS = {
  siliconflow: {
    url: 'https://api.siliconflow.cn/v1/chat/completions',
    model: 'XiaomiMiMo/MiMo-7B-RL'
  },
  deepseek: {
    url: 'https://api.deepseek.com/v1/chat/completions',
    model: 'deepseek-chat'
  }
}

function getAPIConfig() {
  const provider = process.env.AI_API_PROVIDER || 'siliconflow'
  const config = PROVIDERS[provider] || PROVIDERS.mimo
  return {
    url: process.env.AI_API_URL || config.url,
    model: config.model,
    apiKey: process.env.AI_API_KEY || ''
  }
}

exports.main = async (event, context) => {
  const { OPENID } = cloud.getWXContext()

  // 调试：检查环境变量是否生效
  if (event.action === 'debug') {
    const config = getAPIConfig()
    return {
      data: {
        provider: process.env.AI_API_PROVIDER || '未设置',
        hasKey: !!config.apiKey,
        keyPrefix: config.apiKey ? config.apiKey.substring(0, 8) + '...' : '无',
        url: config.url,
        model: config.model
      }
    }
  }

  switch (event.action) {
    case 'chat':
      return await handleChat(event, OPENID)
    case 'diet_advice':
      return await handleDietAdvice(event, OPENID)
    case 'training_plan':
      return await handleTrainingPlan(event, OPENID)
    default:
      return { data: null, error: 'Unknown action' }
  }
}

async function callAI(messages) {
  const config = getAPIConfig()

  // 如果没有配置 API Key，返回模拟数据
  if (!config.apiKey) {
    return getMockReply(messages[messages.length - 1].content)
  }

  try {
    const res = await new Promise((resolve, reject) => {
      const https = require('https')
      const url = new URL(config.url)
      const postData = JSON.stringify({
        model: config.model,
        messages: messages,
        max_tokens: 1000,
        temperature: 0.7
      })

      const options = {
        hostname: url.hostname,
        port: 443,
        path: url.pathname,
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${config.apiKey}`,
          'Content-Length': Buffer.byteLength(postData)
        }
      }

      const req = https.request(options, (res) => {
        let data = ''
        res.on('data', (chunk) => data += chunk)
        res.on('end', () => {
          try {
            resolve(JSON.parse(data))
          } catch (e) {
            reject(new Error('API 返回格式错误: ' + data.substring(0, 200)))
          }
        })
      })
      req.on('error', reject)
      req.write(postData)
      req.end()
    })

    if (res.choices && res.choices[0]) {
      return res.choices[0].message.content
    }
    // API 返回了但没有正常内容
    console.error('API 返回异常:', JSON.stringify(res).substring(0, 500))
    return 'AI 服务返回异常：' + (res.error?.message || res.message || JSON.stringify(res).substring(0, 100))
  } catch (e) {
    console.error('AI API 调用失败:', e.message)
    return 'AI 服务连接失败：' + e.message
  }
}

function getMockReply(question) {
  const replies = {
    '减脂': '减脂的关键是热量缺口。建议：\n1. 每日热量摄入减少 300-500kcal\n2. 蛋白质摄入 1.6-2g/kg 体重\n3. 每周 3-4 次有氧 + 力量训练\n4. 保持充足睡眠 7-8 小时',
    '增肌': '增肌需要热量盈余和足够训练刺激：\n1. 每日热量盈余 200-300kcal\n2. 蛋白质 1.8-2.2g/kg 体重\n3. 渐进超负荷训练\n4. 每个肌群每周训练 2 次',
    '深蹲': '深蹲膝盖疼常见原因：\n1. 膝盖内扣 - 注意膝盖与脚尖方向一致\n2. 蹲得不够深 - 至少与地面平行\n3. 热身不充分 - 做好髋膝踝热身\n4. 重量过大 - 先用轻重量找感觉',
    '蛋白质': '蛋白质建议摄入量：\n- 普通人：0.8-1g/kg 体重\n- 减脂期：1.6-2g/kg 体重\n- 增肌期：1.8-2.2g/kg 体重\n\n优质蛋白来源：鸡胸肉、鸡蛋、鱼虾、牛肉、豆腐',
    '默认': '你好！作为你的 AI 健身教练，我可以帮你解答关于训练、饮食、恢复等方面的问题。请问你想了解什么？'
  }

  for (const [key, reply] of Object.entries(replies)) {
    if (key !== '默认' && question.includes(key)) {
      return reply
    }
  }
  return replies['默认']
}

async function handleChat(event, openid) {
  const { message, history = [], context = {} } = event

  const systemPrompt = `你是一个专业的健身教练 AI 助手。用户信息：
- 昵称：${context.userName || '用户'}
- 当前体重：${context.weight || '未知'}kg
- 身高：${context.height || '未知'}cm
- 目标体重：${context.target || '未知'}kg

请用简洁、专业的语言回答健身相关问题。回答控制在 200 字以内。`

  const messages = [
    { role: 'system', content: systemPrompt },
    ...history.slice(-10),
    { role: 'user', content: message }
  ]

  const reply = await callAI(messages)

  return { data: { reply } }
}

async function handleDietAdvice(event, openid) {
  const { targetCalories = 2000, currentWeight, targetWeight, type } = event

  const prompt = `根据以下信息生成每日饮食计划：
- 目标热量：${targetCalories}kcal
- 当前体重：${currentWeight}kg
- 目标体重：${targetWeight}kg

请返回 JSON 格式：
{
  "meals": [
    { "name": "早餐", "icon": "🌅", "calories": 400, "foods": ["食物1", "食物2"] }
  ],
  "tips": [
    { "icon": "💧", "text": "提示内容" }
  ]
}`

  const reply = await callAI([
    { role: 'system', content: '你是营养师 AI，返回 JSON 格式的饮食建议。' },
    { role: 'user', content: prompt }
  ])

  try {
    const jsonMatch = reply.match(/\{[\s\S]*\}/)
    if (jsonMatch) {
      return { data: JSON.parse(jsonMatch[0]) }
    }
  } catch (e) {}

  return { data: null }
}

async function handleTrainingPlan(event, openid) {
  const { weight, targetWeight, height, age, level, goal } = event

  const prompt = `根据以下信息生成一周训练计划：
- 体重：${weight}kg，目标：${targetWeight}kg
- 身高：${height}cm，年龄：${age}岁
- 水平：${level}，目标：${goal}

请返回 JSON 格式：
{
  "plan": {
    "name": "计划名称",
    "description": "计划描述",
    "tags": ["标签1", "标签2"],
    "days": [
      {
        "name": "周一 · 部位",
        "focus": "训练重点",
        "exercises": [
          { "name": "动作名", "sets": 4, "reps": 10, "rest": 90 }
        ]
      }
    ]
  }
}`

  const reply = await callAI([
    { role: 'system', content: '你是专业健身教练，返回 JSON 格式的训练计划。' },
    { role: 'user', content: prompt }
  ])

  try {
    const jsonMatch = reply.match(/\{[\s\S]*\}/)
    if (jsonMatch) {
      return { data: JSON.parse(jsonMatch[0]) }
    }
  } catch (e) {}

  return { data: null }
}

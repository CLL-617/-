# AI 健身减脂助手 - 产品设计规格

> 日期：2026-05-23
> 版本：MVP v1.0
> 状态：待用户审查

---

## 1. 产品概述

### 1.1 产品定位
面向年轻人的智能健身减脂微信小程序，提供训练计划、饮食记录、热量统计、打卡追踪等功能。

### 1.2 目标用户
- 18-35 岁有减脂需求的年轻人
- 健身新手到中级用户
- 希望有结构化训练和饮食指导

### 1.3 MVP 范围
第一期：首页、训练、饮食、个人中心（4 个模块，10 个页面）
第二期（迭代）：数据中心图表、AI 对话式助手

---

## 2. 技术架构

### 2.1 技术选型
| 层级 | 技术 | 说明 |
|------|------|------|
| 前端 | UniApp + Vue3 | 跨平台，一套代码 |
| 状态管理 | Pinia | Vue3 官方推荐 |
| UI 框架 | 自定义组件 | 深色主题 + 荧光绿 |
| 图表（二期） | ECharts | 数据可视化 |
| 后端 | 微信云开发 | 云函数 + 云数据库 |
| 数据库 | 云数据库（MongoDB） | 文档型，灵活 |
| 存储 | 云存储 | GIF、图片 |
| AI（二期） | 大模型 API | 预留接口，不绑定具体模型 |

### 2.2 架构图
```
┌─────────────────────────────────────┐
│         UniApp + Vue3 前端          │
│  ┌──────┬──────┬──────┬──────┐     │
│  │ 首页 │ 训练 │ 饮食 │ 我的 │     │
│  └──┬───┴──┬───┴──┬───┴──┬───┘     │
│     └──────┴──────┴──────┘         │
│            ↓ wx.cloud.callFunction │
├─────────────────────────────────────┤
│         微信云开发                   │
│  ┌──────────┐  ┌──────────┐        │
│  │  云函数   │  │  云数据库 │        │
│  │  (Node)  │  │ (MongoDB)│        │
│  └──────────┘  └──────────┘        │
│  ┌──────────┐  ┌──────────┐        │
│  │  云存储   │  │ AI 接口  │        │
│  │  (GIF)   │  │ (预留)   │        │
│  └──────────┘  └──────────┘        │
└─────────────────────────────────────┘
```

---

## 3. UI 设计规范

### 3.1 色彩系统
| 变量 | 色值 | 用途 |
|------|------|------|
| `--bg-primary` | `#1A1A2E` | 页面背景 |
| `--bg-card` | `#16213E` | 卡片背景 |
| `--accent` | `#00F5A0` | 强调色（荧光绿） |
| `--accent-dim` | `#00F5A033` | 强调色透明度 20% |
| `--text-primary` | `#E0E0E0` | 主文字 |
| `--text-secondary` | `#8892B0` | 次要文字 |
| `--text-muted` | `#4A5568` | 弱化文字 |
| `--danger` | `#FF6B6B` | 警告/超标 |
| `--success` | `#00F5A0` | 成功 |

### 3.2 间距系统
- 页面内边距：`32rpx`
- 卡片间距：`24rpx`
- 卡片内边距：`32rpx`
- 圆角：`16rpx`

### 3.3 字体
- 标题：`36rpx` `font-weight: 700`
- 正文：`28rpx` `font-weight: 400`
- 辅助：`24rpx` `font-weight: 400`
- 数字强调：`48rpx` `font-weight: 700`

---

## 4. 页面设计

### 4.1 首页 (pages/index)
**功能**：
- 顶部：问候语 + 日期
- 进度环：今日热量摄入 vs 目标
- 数据卡片：运动时长、摄入热量、打卡天数
- AI 建议卡片：每日一句建议
- 快捷入口：去训练、去记录

**交互**：
- 进度环可点击跳转饮食页
- AI 建议卡片每日更新
- 打卡按钮（每日一次）

### 4.2 训练主页 (pages/training)
**功能**：
- 分类 Tab：全部 / 胸部 / 背部 / 腿部 / 肩部 / HIIT
- 每个分类显示训练计划卡片
- 卡片内容：名称、时长、动作数、难度标签

**交互**：
- 点击卡片进入训练详情
- Tab 切换带动画

### 4.3 训练详情 (pages/training/detail)
**功能**：
- 训练动作列表
- 每个动作：GIF 演示、名称、组数 x 次数、休息时间
- 底部：开始训练按钮

**交互**：
- GIF 区域可放大查看
- 开始训练后进入倒计时模式（可选）

### 4.4 饮食主页 (pages/diet)
**功能**：
- 日期选择器
- 四餐卡片：早餐、午餐、晚餐、加餐
- 每餐显示：食物列表、小计热量
- 底部汇总：总热量、蛋白质、碳水、脂肪
- 进度条：各营养素 vs 目标

**交互**：
- 点击餐次卡片展开食物列表
- 右下角 FAB 按钮添加食物
- 左滑删除食物条目

### 4.5 添加食物 (pages/diet/add)
**功能**：
- 搜索框：搜索食物库
- 热门食物列表
- 手动输入：名称、热量、营养素
- 数量选择器

**交互**：
- 搜索实时过滤
- 选择食物后设置数量
- 确认后返回饮食页

### 4.6 个人中心 (pages/mine)
**功能**：
- 头像 + 昵称
- 目标卡片：目标体重、已减重、剩余天数
- 功能列表：编辑资料、历史记录、设置、关于

### 4.7 编辑资料 (pages/mine/profile)
**功能**：
- 头像修改
- 身高、当前体重、目标体重、生日
- BMI 自动计算显示

### 4.8 历史记录 (pages/mine/history)
**功能**：
- 打卡日历（月视图）
- 体重曲线（简单折线，二期用 ECharts）
- 打卡统计：连续天数、本月天数

### 4.9 登录页 (pages/login)
**功能**：
- 品牌 Logo
- 微信一键登录按钮
- 隐私协议勾选

### 4.10 打卡页 (pages/index/checkin)
**功能**：
- 今日体重输入
- 运动时长输入
- 训练类型选择
- 备注输入
- 确认打卡

---

## 5. 数据库设计

### 5.1 users - 用户表
```json
{
  "_id": "openid (微信自动获取)",
  "nickName": "string",
  "avatarUrl": "string (云存储URL)",
  "gender": "number (0未知 1男 2女)",
  "height": "number (cm)",
  "currentWeight": "number (kg)",
  "targetWeight": "number (kg)",
  "birthday": "string (YYYY-MM-DD)",
  "targetDays": "number (目标天数，默认90)",
  "createdAt": "Date",
  "updatedAt": "Date"
}
```
**索引**：`_id`（主键）

### 5.2 checkins - 打卡记录
```json
{
  "_id": "自动生成",
  "userId": "string (openid)",
  "date": "string (YYYY-MM-DD)",
  "weight": "number (kg)",
  "exerciseMinutes": "number",
  "exerciseType": "string (chest/back/leg/shoulder/hiit)",
  "note": "string",
  "createdAt": "Date"
}
```
**索引**：`{ userId: 1, date: 1 }`（唯一）

### 5.3 training_plans - 训练计划
```json
{
  "_id": "自动生成",
  "category": "string",
  "name": "string",
  "duration": "number (分钟)",
  "difficulty": "string (easy/medium/hard)",
  "exercises": [
    {
      "name": "string",
      "description": "string",
      "sets": "number",
      "reps": "number",
      "gifUrl": "string (云存储URL)",
      "restSeconds": "number"
    }
  ]
}
```
**索引**：`{ category: 1 }`

### 5.4 diet_records - 饮食记录
```json
{
  "_id": "自动生成",
  "userId": "string (openid)",
  "date": "string (YYYY-MM-DD)",
  "mealType": "string (breakfast/lunch/dinner/snack)",
  "foods": [
    {
      "foodId": "string",
      "name": "string",
      "amount": "number",
      "unit": "string",
      "calories": "number",
      "protein": "number",
      "carbs": "number",
      "fat": "number"
    }
  ],
  "totalCalories": "number",
  "totalProtein": "number",
  "totalCarbs": "number",
  "totalFat": "number",
  "createdAt": "Date"
}
```
**索引**：`{ userId: 1, date: 1, mealType: 1 }`

### 5.5 food_library - 食物库
```json
{
  "_id": "自动生成",
  "name": "string",
  "category": "string (主食/肉类/蛋类/蔬菜/水果/饮品/零食)",
  "calories": "number (每100g)",
  "protein": "number (g)",
  "carbs": "number (g)",
  "fat": "number (g)",
  "unit": "string (个/碗/杯/片)",
  "unitWeight": "number (每单位克数)"
}
```
**索引**：`{ name: 1 }`, `{ category: 1 }`

### 5.6 ai_suggestions - AI 建议缓存
```json
{
  "_id": "自动生成",
  "userId": "string (openid)",
  "date": "string (YYYY-MM-DD)",
  "type": "string (daily/weekly)",
  "content": "string",
  "createdAt": "Date"
}
```
**索引**：`{ userId: 1, date: 1, type: 1 }`

---

## 6. 云函数 API 设计

### 6.1 user 云函数
| action | 说明 | 参数 | 返回 |
|--------|------|------|------|
| `login` | 登录/注册 | `userInfo` | 用户数据 |
| `getProfile` | 获取资料 | - | 用户数据 |
| `updateProfile` | 更新资料 | `height, weight, targetWeight...` | 更新结果 |

### 6.2 checkin 云函数
| action | 说明 | 参数 | 返回 |
|--------|------|------|------|
| `checkin` | 打卡 | `weight, exerciseMinutes, exerciseType, note` | 打卡记录 |
| `getHistory` | 获取历史 | `month` | 打卡列表 |
| `getStats` | 获取统计 | - | 连续天数、本月天数 |

### 6.3 training 云函数
| action | 说明 | 参数 | 返回 |
|--------|------|------|------|
| `getList` | 获取列表 | `category` | 训练计划列表 |
| `getDetail` | 获取详情 | `planId` | 训练计划详情 |
| `seed` | 初始化数据 | - | 种子数据结果 |

### 6.4 diet 云函数
| action | 说明 | 参数 | 返回 |
|--------|------|------|------|
| `getRecords` | 获取记录 | `date` | 当日饮食记录 |
| `addFood` | 添加食物 | `date, mealType, food` | 更新后的记录 |
| `removeFood` | 删除食物 | `recordId, foodIndex` | 更新后的记录 |
| `searchFood` | 搜索食物库 | `keyword` | 食物列表 |
| `getDailySummary` | 获取日汇总 | `date` | 总热量、营养素 |

---

## 7. 状态管理 (Pinia)

### 7.1 user store
```js
state: {
  userInfo: null,      // 用户信息
  isLoggedIn: false,   // 登录状态
  bmi: 0               // 自动计算
}
```

### 7.2 diet store
```js
state: {
  currentDate: '',     // 当前查看日期
  records: [],         // 当日记录
  dailySummary: {      // 日汇总
    calories: 0, protein: 0, carbs: 0, fat: 0
  },
  targets: {           // 目标值
    calories: 2000, protein: 150, carbs: 250, fat: 65
  }
}
```

### 7.3 training store
```js
state: {
  category: 'all',     // 当前分类
  plans: [],           // 训练列表
  currentPlan: null    // 当前计划
}
```

---

## 8. Mock 数据

种子数据包含：
- 5 个训练计划（胸/背/腿/肩/HIIT 各 1 个）
- 每个计划 4-6 个动作
- 50+ 常见食物（覆盖主食、肉类、蛋类、蔬菜、水果、饮品）
- 预置 AI 建议模板

---

## 9. 开发顺序

### Phase 1：项目搭建
1. 初始化 UniApp 项目
2. 配置云开发环境
3. 搭建目录结构
4. 配置全局样式和主题

### Phase 2：基础页面
5. 登录页 + 微信登录逻辑
6. 首页框架
7. 个人中心 + 编辑资料

### Phase 3：核心功能
8. 训练模块（列表 + 详情）
9. 饮食模块（记录 + 添加食物）
10. 打卡功能

### Phase 4：数据联动
11. 云函数联调
12. 数据统计展示
13. 历史记录页面

### Phase 5：收尾
14. 种子数据脚本
15. 样式打磨
16. README 编写

---

## 10. 约束与假设

### 约束
- 微信小程序包大小限制 2MB（分包后可到 20MB）
- 云函数冷启动首次约 1-2s
- 云数据库单次查询最多返回 100 条
- 训练 GIF 需上传到云存储

### 假设
- 用户使用微信登录，无需额外注册
- 食物库为预置数据，不支持用户自定义（MVP 阶段）
- AI 建议在二期实现，一期显示预置模板
- 不涉及支付功能

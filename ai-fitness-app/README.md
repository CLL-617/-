# AI 健身减脂助手

面向年轻人的智能健身减脂微信小程序。

## 功能

- **首页**：今日数据、进度环、AI 建议、快捷入口
- **训练**：分类浏览（胸/背/腿/肩/HIIT）、动作详情、GIF 演示
- **饮食**：四餐记录、营养统计、食物库搜索
- **我的**：个人资料、打卡日历、历史记录
- **打卡**：每日体重、运动记录

## 技术栈

- 前端：UniApp + Vue3 + Pinia
- 后端：微信云开发（云函数 + 云数据库）
- 数据库：MongoDB（云数据库）

## 快速开始

### 1. 安装依赖

```bash
npm install
```

### 2. 配置云开发

1. 在微信公众平台创建小程序
2. 开通云开发，获取环境 ID
3. 修改 `src/App.vue` 中的 `env` 为你的环境 ID

### 3. 上传云函数

在微信开发者工具中：
1. 右键 `cloud/functions` 目录
2. 选择「上传并部署：云端安装依赖」
3. 逐个上传所有云函数（user, training, diet, checkin, seed）

### 4. 初始化种子数据

在云开发控制台调用 `seed` 云函数，或在小程序中调用：

```js
wx.cloud.callFunction({ name: 'seed' })
```

### 5. 开发运行

```bash
npm run dev:mp-weixin
```

用微信开发者工具打开 `dist/dev/mp-weixin` 目录。

## 目录结构

```
ai-fitness-app/
├── src/
│   ├── pages/              # 页面（10个）
│   │   ├── index/          # 首页 + 打卡
│   │   ├── training/       # 训练列表 + 详情
│   │   ├── diet/           # 饮食记录 + 添加食物
│   │   ├── mine/           # 个人中心 + 编辑资料 + 历史
│   │   └── login/          # 登录
│   ├── components/         # 公共组件（5个）
│   ├── store/              # Pinia 状态管理
│   ├── api/                # 云函数调用封装
│   ├── utils/              # 工具函数
│   └── static/             # 静态资源
├── cloud/functions/        # 云函数（5个）
│   ├── user/               # 用户相关
│   ├── training/           # 训练相关
│   ├── diet/               # 饮食相关
│   ├── checkin/            # 打卡相关
│   └── seed/               # 种子数据
├── package.json
└── README.md
```

## UI 主题

| 元素 | 色值 | 用途 |
|------|------|------|
| 背景色 | `#1A1A2E` | 页面背景 |
| 卡片色 | `#16213E` | 卡片背景 |
| 强调色 | `#00F5A0` | 荧光绿，按钮/高亮 |
| 文字色 | `#E0E0E0` | 主文字 |

## 数据库集合

| 集合 | 说明 |
|------|------|
| `users` | 用户信息 |
| `checkins` | 打卡记录 |
| `training_plans` | 训练计划 |
| `diet_records` | 饮食记录 |
| `food_library` | 食物库（35种常见食物） |
| `ai_suggestions` | AI 建议缓存 |

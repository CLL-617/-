# 迹迹可寻 - 系统设计规格说明

> 记录生活中的每一帧，收纳生活中所有碎片

## 1. 项目概述

### 1.1 产品定位
"迹迹可寻"是一款个人生活记录系统，用于记录生活中的美好瞬间、重要日期、消费情况和旅行足迹。系统默认私密，用户可选择性分享给指定好友。

### 1.2 目标用户
- 喜欢记录生活的人
- 需要管理个人财务的人
- 热爱旅行、想要记录足迹的人

### 1.3 核心价值
- 安静地记录，不被社交压力打扰
- 系统化地整理生活碎片
- 可视化地回顾人生轨迹

## 2. 技术架构

### 2.1 技术栈
| 层次 | 技术选型 | 版本 |
|------|----------|------|
| 前端 | Vue.js + Element UI | Vue 3.x |
| 后端 | Spring Boot + MyBatis | 2.7.x |
| 数据库 | MySQL | 8.0 |
| 文件存储 | 本地文件系统 | - |
| 认证 | JWT | - |

### 2.2 系统架构图

```
┌─────────────────────────────────────────────┐
│              Vue.js 前端 (SPA)              │
│  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐  │
│  │首页 │ │记录 │ │照片 │ │打卡 │ │统计 │  │
│  └─────┘ └─────┘ └─────┘ └─────┘ └─────┘  │
└─────────────────────┬───────────────────────┘
                      │ REST API (JSON)
┌─────────────────────▼───────────────────────┐
│           Spring Boot 后端                  │
│  ┌───────────────────────────────────────┐  │
│  │  Controller 层 (API接口)              │  │
│  ├───────────────────────────────────────┤  │
│  │  Service 层 (业务逻辑)                │  │
│  ├───────────────────────────────────────┤  │
│  │  Mapper 层 (数据访问 - MyBatis)       │  │
│  └───────────────────────────────────────┘  │
└─────────────────────┬───────────────────────┘
                      │
         ┌────────────┼────────────┐
         ▼            ▼            ▼
    ┌─────────┐  ┌─────────┐  ┌─────────┐
    │  MySQL  │  │ 文件系统 │  │  Redis  │
    │ 业务数据 │  │ 图片存储 │  │ 缓存(可)│
    └─────────┘  └─────────┘  └─────────┘
```

## 3. 数据库设计

### 3.1 用户表 (t_user)
```sql
CREATE TABLE t_user (
    user_id      BIGINT PRIMARY KEY AUTO_INCREMENT,
    username     VARCHAR(50) NOT NULL UNIQUE,
    password     VARCHAR(128) NOT NULL,
    nickname     VARCHAR(50),
    avatar       VARCHAR(255),
    email        VARCHAR(100),
    phone        VARCHAR(11),
    create_time  DATETIME DEFAULT CURRENT_TIMESTAMP,
    update_time  DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
```

### 3.2 生活记录表 (t_record)
```sql
CREATE TABLE t_record (
    record_id    BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id      BIGINT NOT NULL,
    content      TEXT NOT NULL,
    mood         VARCHAR(20),          -- 心情标签：开心、平静、难过等
    location     VARCHAR(200),         -- 位置信息
    is_public    TINYINT DEFAULT 0,    -- 0=仅自己 1=可分享
    like_count   INT DEFAULT 0,        -- 点赞数（自己给自己点赞）
    create_time  DATETIME DEFAULT CURRENT_TIMESTAMP,
    update_time  DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
);
```

### 3.3 照片表 (t_photo)
```sql
CREATE TABLE t_photo (
    photo_id       BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id        BIGINT NOT NULL,
    record_id      BIGINT,              -- 关联记录，可为空（独立照片）
    file_path      VARCHAR(500) NOT NULL,
    thumbnail_path VARCHAR(500),
    original_name  VARCHAR(200),
    file_size      BIGINT,
    city           VARCHAR(50),          -- 关联城市
    tags           VARCHAR(200),         -- 标签，逗号分隔
    upload_time    DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id),
    FOREIGN KEY (record_id) REFERENCES t_record(record_id)
);
```

### 3.4 提醒表 (t_reminder)
```sql
CREATE TABLE t_reminder (
    reminder_id   BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id       BIGINT NOT NULL,
    title         VARCHAR(100) NOT NULL,
    reminder_type VARCHAR(20) NOT NULL,  -- birthday/anniversary/custom
    reminder_date DATE NOT NULL,
    is_recurring  TINYINT DEFAULT 1,     -- 是否每年重复
    description   VARCHAR(500),
    is_notified   TINYINT DEFAULT 0,     -- 今年是否已通知
    create_time   DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
);
```

### 3.5 消费记录表 (t_expense)
```sql
CREATE TABLE t_expense (
    expense_id   BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id      BIGINT NOT NULL,
    amount       DECIMAL(10,2) NOT NULL,
    category     VARCHAR(30) NOT NULL,   -- 餐饮/交通/购物/娱乐/住房/其他
    description  VARCHAR(200),
    expense_date DATE NOT NULL,
    create_time  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
);
```

### 3.6 城市打卡表 (t_city_checkin)
```sql
CREATE TABLE t_city_checkin (
    checkin_id   BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id      BIGINT NOT NULL,
    city_name    VARCHAR(50) NOT NULL,
    province     VARCHAR(50),
    checkin_date DATE NOT NULL,
    notes        TEXT,                   -- 打卡笔记
    rating       TINYINT,               -- 评分1-5
    create_time  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
);
```

### 3.7 美食记录表 (t_food_record)
```sql
CREATE TABLE t_food_record (
    food_id      BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id      BIGINT NOT NULL,
    checkin_id   BIGINT,                -- 关联城市打卡
    food_name    VARCHAR(100) NOT NULL,
    restaurant   VARCHAR(100),
    city         VARCHAR(50),
    rating       TINYINT,               -- 评分1-5
    photo_ids    VARCHAR(500),           -- 关联照片ID，逗号分隔
    notes        VARCHAR(500),
    record_date  DATE NOT NULL,
    create_time  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id),
    FOREIGN KEY (checkin_id) REFERENCES t_city_checkin(checkin_id)
);
```

## 4. 功能模块设计

### 4.1 首页仪表盘
- 今日提醒（最近7天内的生日、纪念日）
- 最近动态（最近5条生活记录）
- 快捷操作入口（记录、拍照、记账、打卡）
- 本月消费概览

### 4.2 生活记录（私密朋友圈）
- 时间线卡片流，按日期分组
- 每条记录支持：文字 + 多张图片 + 位置 + 心情
- 默认仅自己可见
- 支持编辑、删除
- 支持点赞（自己给自己点赞）

### 4.3 照片墙
- 瀑布流展示
- 按时间、相册、标签筛选
- 点击放大查看
- 上传时自动压缩生成缩略图

### 4.4 日期提醒
- 三种类型：生日、纪念日、自定义
- 首页显示最近7天提醒
- 倒计时显示
- 每年自动重复

### 4.5 消费统计
- 快速记账：金额 + 分类 + 备注
- 月度/年度统计
- 分类消费饼图
- 消费趋势折线图

### 4.6 旅行打卡
- 中国地图可视化
- 去过的城市高亮显示
- 城市详情页
- 美食打卡记录

## 5. API接口设计

### 5.1 用户接口
| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/user/register | 注册 |
| POST | /api/user/login | 登录 |
| GET | /api/user/profile | 获取个人信息 |
| PUT | /api/user/profile | 更新个人信息 |

### 5.2 记录接口
| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/record | 创建记录 |
| GET | /api/record/list | 获取记录列表 |
| GET | /api/record/{id} | 获取记录详情 |
| PUT | /api/record/{id} | 更新记录 |
| DELETE | /api/record/{id} | 删除记录 |
| POST | /api/record/{id}/like | 点赞 |

### 5.3 照片接口
| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/photo/upload | 上传照片 |
| GET | /api/photo/list | 获取照片列表 |
| DELETE | /api/photo/{id} | 删除照片 |

### 5.4 提醒接口
| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/reminder | 创建提醒 |
| GET | /api/reminder/list | 获取提醒列表 |
| GET | /api/reminder/upcoming | 获取即将到期的提醒 |
| PUT | /api/reminder/{id} | 更新提醒 |
| DELETE | /api/reminder/{id} | 删除提醒 |

### 5.5 消费接口
| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/expense | 记账 |
| GET | /api/expense/list | 获取消费列表 |
| GET | /api/expense/statistics | 获取统计数据 |
| DELETE | /api/expense/{id} | 删除记录 |

### 5.6 打卡接口
| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/checkin | 城市打卡 |
| GET | /api/checkin/list | 获取打卡列表 |
| GET | /api/checkin/map | 获取地图数据 |
| POST | /api/food | 美食打卡 |
| GET | /api/food/list | 获取美食列表 |

## 6. 前端页面路由

| 路径 | 页面 | 说明 |
|------|------|------|
| / | 首页仪表盘 | 今日提醒、最近动态、快捷入口 |
| /record | 生活记录 | 时间线卡片流 |
| /record/create | 创建记录 | 编辑新记录 |
| /photo | 照片墙 | 瀑布流展示 |
| /reminder | 日期提醒 | 提醒列表 |
| /expense | 消费统计 | 记账与统计 |
| /checkin | 旅行打卡 | 地图与城市列表 |
| /food | 美食记录 | 美食打卡 |
| /profile | 个人中心 | 设置、数据导出 |

## 7. UI设计规范

### 7.1 色彩方案
- 主色：薄荷绿 #67C23A
- 辅助色：天空蓝 #409EFF
- 背景色：米白 #FAFAFA
- 文字色：深灰 #303133
- 次要文字：灰色 #909399

### 7.2 设计风格
- 清新自然风
- 大圆角设计 (12px-16px)
- 轻微阴影
- 卡片式布局
- 简洁图标

### 7.3 响应式设计
- 移动端优先
- 支持手机、平板、桌面端
- 断点：768px, 1024px, 1440px

## 8. 项目结构

### 8.1 后端结构
```
traces-backend/
├── src/main/java/com/traces/
│   ├── controller/          # API控制器
│   ├── service/             # 业务逻辑
│   ├── mapper/              # MyBatis映射器
│   ├── entity/              # 实体类
│   ├── dto/                 # 数据传输对象
│   ├── config/              # 配置类
│   └── util/                # 工具类
├── src/main/resources/
│   ├── mapper/              # MyBatis XML
│   ├── application.yml      # 配置文件
│   └── static/              # 静态资源
└── pom.xml
```

### 8.2 前端结构
```
traces-frontend/
├── src/
│   ├── api/                 # API调用
│   ├── assets/              # 静态资源
│   ├── components/          # 公共组件
│   ├── router/              # 路由配置
│   ├── store/               # 状态管理
│   ├── views/               # 页面组件
│   │   ├── Home.vue
│   │   ├── Record.vue
│   │   ├── Photo.vue
│   │   ├── Reminder.vue
│   │   ├── Expense.vue
│   │   ├── Checkin.vue
│   │   └── Profile.vue
│   ├── App.vue
│   └── main.js
├── package.json
└── vite.config.js
```

## 9. 开发计划

### Phase 1：基础框架（第1-2天）
- 搭建前后端项目框架
- 实现用户注册登录
- 配置数据库和MyBatis

### Phase 2：核心功能（第3-5天）
- 生活记录模块（CRUD + 时间线）
- 照片上传与展示
- 日期提醒模块

### Phase 3：扩展功能（第6-7天）
- 消费统计模块
- 旅行打卡模块
- 首页仪表盘

### Phase 4：优化完善（第8天）
- UI美化
- 响应式适配
- 数据导出功能

---

*设计完成时间：2026-06-02*
*设计者：Claude + 用户协作*

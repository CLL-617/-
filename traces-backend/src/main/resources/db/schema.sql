CREATE DATABASE IF NOT EXISTS traces_db DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE traces_db;

-- 用户表
CREATE TABLE IF NOT EXISTS t_user (
    user_id      BIGINT PRIMARY KEY AUTO_INCREMENT,
    username     VARCHAR(50) NOT NULL UNIQUE COMMENT '登录账号',
    password     VARCHAR(128) NOT NULL COMMENT '加密密码',
    nickname     VARCHAR(50) COMMENT '昵称',
    avatar       VARCHAR(255) COMMENT '头像路径',
    email        VARCHAR(100) COMMENT '邮箱',
    phone        VARCHAR(11) COMMENT '手机号',
    create_time  DATETIME DEFAULT CURRENT_TIMESTAMP,
    update_time  DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- 生活记录表
CREATE TABLE IF NOT EXISTS t_record (
    record_id    BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id      BIGINT NOT NULL COMMENT '用户ID',
    content      TEXT NOT NULL COMMENT '记录内容',
    mood         VARCHAR(20) COMMENT '心情标签',
    location     VARCHAR(200) COMMENT '位置信息',
    is_public    TINYINT DEFAULT 0 COMMENT '0=仅自己 1=可分享',
    like_count   INT DEFAULT 0 COMMENT '点赞数',
    create_time  DATETIME DEFAULT CURRENT_TIMESTAMP,
    update_time  DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='生活记录表';

-- 照片表
CREATE TABLE IF NOT EXISTS t_photo (
    photo_id       BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id        BIGINT NOT NULL COMMENT '用户ID',
    record_id      BIGINT COMMENT '关联记录ID',
    file_path      VARCHAR(500) NOT NULL COMMENT '文件路径',
    thumbnail_path VARCHAR(500) COMMENT '缩略图路径',
    original_name  VARCHAR(200) COMMENT '原始文件名',
    file_size      BIGINT COMMENT '文件大小(字节)',
    city           VARCHAR(50) COMMENT '关联城市',
    tags           VARCHAR(200) COMMENT '标签，逗号分隔',
    upload_time    DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id),
    FOREIGN KEY (record_id) REFERENCES t_record(record_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='照片表';

-- 提醒表
CREATE TABLE IF NOT EXISTS t_reminder (
    reminder_id   BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id       BIGINT NOT NULL COMMENT '用户ID',
    title         VARCHAR(100) NOT NULL COMMENT '提醒标题',
    reminder_type VARCHAR(20) NOT NULL COMMENT 'birthday/anniversary/custom',
    reminder_date DATE NOT NULL COMMENT '提醒日期',
    is_recurring  TINYINT DEFAULT 1 COMMENT '是否每年重复',
    description   VARCHAR(500) COMMENT '描述',
    is_notified   TINYINT DEFAULT 0 COMMENT '今年是否已通知',
    create_time   DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='提醒表';

-- 消费记录表
CREATE TABLE IF NOT EXISTS t_expense (
    expense_id   BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id      BIGINT NOT NULL COMMENT '用户ID',
    amount       DECIMAL(10,2) NOT NULL COMMENT '金额',
    category     VARCHAR(30) NOT NULL COMMENT '分类',
    description  VARCHAR(200) COMMENT '描述',
    expense_date DATE NOT NULL COMMENT '消费日期',
    create_time  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='消费记录表';

-- 城市打卡表
CREATE TABLE IF NOT EXISTS t_city_checkin (
    checkin_id   BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id      BIGINT NOT NULL COMMENT '用户ID',
    city_name    VARCHAR(50) NOT NULL COMMENT '城市名',
    province     VARCHAR(50) COMMENT '省份',
    checkin_date DATE NOT NULL COMMENT '打卡日期',
    notes        TEXT COMMENT '打卡笔记',
    rating       TINYINT COMMENT '评分1-5',
    create_time  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='城市打卡表';

-- 美食记录表
CREATE TABLE IF NOT EXISTS t_food_record (
    food_id      BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id      BIGINT NOT NULL COMMENT '用户ID',
    checkin_id   BIGINT COMMENT '关联打卡ID',
    food_name    VARCHAR(100) NOT NULL COMMENT '美食名称',
    restaurant   VARCHAR(100) COMMENT '餐厅名称',
    city         VARCHAR(50) COMMENT '所在城市',
    rating       TINYINT COMMENT '评分1-5',
    photo_ids    VARCHAR(500) COMMENT '照片ID，逗号分隔',
    notes        VARCHAR(500) COMMENT '备注',
    record_date  DATE NOT NULL COMMENT '记录日期',
    create_time  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id),
    FOREIGN KEY (checkin_id) REFERENCES t_city_checkin(checkin_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='美食记录表';

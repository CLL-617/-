-- H2 Database Schema for 迹迹可寻 (Development Mode)

-- 用户表
CREATE TABLE IF NOT EXISTS t_user (
    user_id      BIGINT AUTO_INCREMENT PRIMARY KEY,
    username     VARCHAR(50) NOT NULL UNIQUE,
    password     VARCHAR(128) NOT NULL,
    nickname     VARCHAR(50),
    avatar       VARCHAR(255),
    email        VARCHAR(100),
    phone        VARCHAR(11),
    create_time  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    update_time  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 生活记录表
CREATE TABLE IF NOT EXISTS t_record (
    record_id    BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id      BIGINT NOT NULL,
    content      TEXT NOT NULL,
    mood         VARCHAR(20),
    location     VARCHAR(200),
    is_public    TINYINT DEFAULT 0,
    like_count   INT DEFAULT 0,
    create_time  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    update_time  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
);

-- 照片表
CREATE TABLE IF NOT EXISTS t_photo (
    photo_id       BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id        BIGINT NOT NULL,
    record_id      BIGINT,
    file_path      VARCHAR(500) NOT NULL,
    thumbnail_path VARCHAR(500),
    original_name  VARCHAR(200),
    file_size      BIGINT,
    city           VARCHAR(50),
    tags           VARCHAR(200),
    upload_time    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id),
    FOREIGN KEY (record_id) REFERENCES t_record(record_id)
);

-- 提醒表
CREATE TABLE IF NOT EXISTS t_reminder (
    reminder_id   BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id       BIGINT NOT NULL,
    title         VARCHAR(100) NOT NULL,
    reminder_type VARCHAR(20) NOT NULL,
    reminder_date DATE NOT NULL,
    is_recurring  TINYINT DEFAULT 1,
    description   VARCHAR(500),
    is_notified   TINYINT DEFAULT 0,
    create_time   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
);

-- 消费记录表
CREATE TABLE IF NOT EXISTS t_expense (
    expense_id   BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id      BIGINT NOT NULL,
    amount       DECIMAL(10,2) NOT NULL,
    category     VARCHAR(30) NOT NULL,
    description  VARCHAR(200),
    expense_date DATE NOT NULL,
    create_time  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
);

-- 城市打卡表
CREATE TABLE IF NOT EXISTS t_city_checkin (
    checkin_id   BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id      BIGINT NOT NULL,
    city_name    VARCHAR(50) NOT NULL,
    province     VARCHAR(50),
    checkin_date DATE NOT NULL,
    notes        TEXT,
    rating       TINYINT,
    create_time  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id)
);

-- 美食记录表
CREATE TABLE IF NOT EXISTS t_food_record (
    food_id      BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id      BIGINT NOT NULL,
    checkin_id   BIGINT,
    food_name    VARCHAR(100) NOT NULL,
    restaurant   VARCHAR(100),
    city         VARCHAR(50),
    rating       TINYINT,
    photo_ids    VARCHAR(500),
    notes        VARCHAR(500),
    record_date  DATE NOT NULL,
    create_time  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES t_user(user_id),
    FOREIGN KEY (checkin_id) REFERENCES t_city_checkin(checkin_id)
);

-- 插入测试用户
INSERT INTO t_user (username, password, nickname) VALUES ('test', '123456', '测试用户');

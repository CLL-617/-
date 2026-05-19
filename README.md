# 校园二手图书智能定价与交易匹配系统

基于 E:/shixun/实训/data/raw 中的真实数据（Books、Users、Ratings、OnlineRetail、手机定价），使用 Streamlit + SQLite + Scikit-learn 构建的校园二手图书交易演示系统。

## 数据来源

- **Books.csv** - 27 万+图书信息（ISBN、书名、作者、出版社、出版年份）
- **Users.csv** - 27 万+用户数据（用户ID、年龄）
- **Ratings.csv** - 114 万+评分记录（用户ID、ISBN、评分）
- **OnlineRetail.csv** - 54 万+在线零售交易（商品描述、数量、单价等）
- **train.csv** - 2000 条手机规格与价格区间数据

## 安装依赖

```bash
pip install -r requirements.txt
```

## 一键启动

```bash
streamlit run app.py
```

首次启动会自动：

1. 从 E:/shixun/实训/data/raw 导入真实数据
2. 创建 SQLite 数据库 `campus_market.db`
3. 训练随机森林智能定价模型并保存为 `pricing_model.joblib`

## 测试账号

- 学号：`202600276725`
- 密码：`123456`

也可以在登录页注册新账号。

## 手动导入数据

```bash
python load_shixun_data.py
```

## 手动重训练模型

```bash
python models.py
```

## 文件结构

```text
app.py                 Streamlit 主入口
database.py            SQLite 表定义及 CRUD 操作
models.py              随机森林定价模型训练、预测、持久化
matching.py            买卖双方加权匹配算法
preprocess.py          数据清洗与特征工程
utils.py               密码哈希、校验、格式化等工具
load_shixun_data.py    从 shixun 原始数据导入数据库
generate_mock_data.py  备用模拟数据生成
requirements.txt       Python 依赖
README.md              运行说明
```

## 功能说明

- 用户注册/登录，密码使用 PBKDF2 哈希存储
- 发布物品时自动生成建议价格（基于历史成交数据训练的随机森林模型）
- 浏览在售物品，支持按书名、作者、ISBN 搜索
- 创建求购意向，系统按品类、价格、新旧程度、校区计算匹配分
- 站内消息模拟意向联系
- 评分记录管理
- 实况看板展示统计卡片、图表和最新活动流

## 模型指标

- MAE: ~2.0
- R²: ~0.86
- 训练样本: ~800+ 条成交记录

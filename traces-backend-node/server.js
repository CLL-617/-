const express = require('express');
const cors = require('cors');
const jwt = require('jsonwebtoken');
const multer = require('multer');
const path = require('path');
const fs = require('fs');

const app = express();
const PORT = process.env.PORT || 8000;
const SECRET_KEY = process.env.SECRET_KEY || 'traces-secret-key-2026';

// Middleware
app.use(cors());
app.use(express.json());
// 确保uploads目录存在
const uploadsDir = path.join(__dirname, 'uploads');
if (!fs.existsSync(uploadsDir)) {
    fs.mkdirSync(uploadsDir, { recursive: true });
}
app.use('/uploads', express.static(uploadsDir));

// File upload configuration
const storage = multer.diskStorage({
    destination: (req, file, cb) => {
        const dir = path.join(__dirname, 'uploads', 'photos');
        if (!fs.existsSync(dir)) {
            fs.mkdirSync(dir, { recursive: true });
        }
        cb(null, dir);
    },
    filename: (req, file, cb) => {
        const ext = path.extname(file.originalname);
        cb(null, Date.now() + '-' + Math.round(Math.random() * 1E9) + ext);
    }
});
const upload = multer({ storage });

// File-based database
const DB_FILE = path.join(__dirname, 'data.json');

const loadDB = () => {
    if (fs.existsSync(DB_FILE)) {
        try {
            return JSON.parse(fs.readFileSync(DB_FILE, 'utf8'));
        } catch (e) {
            console.error('Failed to load database:', e);
        }
    }
    return {
        users: [{ userId: 1, username: 'test', password: '123456', nickname: '测试用户', avatar: null, email: null, phone: null }],
        records: [],
        photos: [],
        reminders: [],
        expenses: [],
        checkins: [],
        foods: [],
        nextId: { user: 2, record: 1, photo: 1, reminder: 1, expense: 1, checkin: 1, food: 1 }
    };
};

const saveDB = () => {
    try {
        fs.writeFileSync(DB_FILE, JSON.stringify({ users, records, photos, reminders, expenses, checkins, foods, nextId }, null, 2));
    } catch (e) {
        console.error('Failed to save database:', e);
    }
};

const db = loadDB();
let users = db.users;
let records = db.records;
let photos = db.photos;
let reminders = db.reminders;
let expenses = db.expenses;
let checkins = db.checkins;
let foods = db.foods;
let nextId = db.nextId;

// Auth middleware
const auth = (req, res, next) => {
    const token = req.headers.authorization?.replace('Bearer ', '');
    if (!token) {
        return res.json({ code: 401, message: '未登录' });
    }
    try {
        const decoded = jwt.verify(token, SECRET_KEY);
        req.userId = decoded.userId;
        next();
    } catch (e) {
        res.json({ code: 401, message: 'token无效' });
    }
};

// Helper function
const success = (data) => ({ code: 200, message: 'success', data });
const error = (message) => ({ code: 500, message });

// User API
app.post('/api/user/register', (req, res) => {
    const { username, password, nickname } = req.body;
    if (users.find(u => u.username === username)) {
        return res.json(error('用户名已存在'));
    }
    const user = { userId: nextId.user++, username, password, nickname: nickname || username, avatar: null };
    users.push(user);
    saveDB();
    const token = jwt.sign({ userId: user.userId }, SECRET_KEY, { expiresIn: '7d' });
    res.json(success({ token, user: { ...user, password: undefined } }));
});

app.post('/api/user/login', (req, res) => {
    const { username, password } = req.body;
    const user = users.find(u => u.username === username && u.password === password);
    if (!user) {
        return res.json(error('用户名或密码错误'));
    }
    const token = jwt.sign({ userId: user.userId }, SECRET_KEY, { expiresIn: '7d' });
    res.json(success({ token, user: { ...user, password: undefined } }));
});

app.get('/api/user/profile', auth, (req, res) => {
    const user = users.find(u => u.userId === req.userId);
    res.json(success({ ...user, password: undefined }));
});

app.put('/api/user/profile', auth, (req, res) => {
    const user = users.find(u => u.userId === req.userId);
    if (user) {
        Object.assign(user, req.body);
        saveDB();
        res.json(success({ ...user, password: undefined }));
    } else {
        res.json(error('用户不存在'));
    }
});

// Record API
app.post('/api/record', auth, (req, res) => {
    const record = {
        recordId: nextId.record++,
        userId: req.userId,
        content: req.body.content,
        mood: req.body.mood || null,
        location: req.body.location || null,
        photoIds: req.body.photoIds || [],
        likeCount: 0,
        createTime: new Date().toISOString(),
        updateTime: new Date().toISOString()
    };

    // 更新照片的recordId，关联到这条记录
    if (record.photoIds && record.photoIds.length > 0) {
        record.photoIds.forEach(photoId => {
            const photo = photos.find(p => p.photoId === photoId);
            if (photo) {
                photo.recordId = record.recordId;
            }
        });
    }

    records.unshift(record);
    saveDB();
    res.json(success(record));
});

app.get('/api/record/list', auth, (req, res) => {
    const page = parseInt(req.query.page) || 1;
    const pageSize = parseInt(req.query.pageSize) || 10;
    const userRecords = records.filter(r => r.userId === req.userId);
    const start = (page - 1) * pageSize;
    const paginatedRecords = userRecords.slice(start, start + pageSize).map(r => ({
        ...r,
        photos: photos.filter(p => p.recordId === r.recordId)
    }));
    res.json(success({ records: paginatedRecords, total: userRecords.length, page, pageSize }));
});

app.get('/api/record/:id', auth, (req, res) => {
    const record = records.find(r => r.recordId === parseInt(req.params.id));
    if (record) {
        res.json(success({ ...record, photos: photos.filter(p => p.recordId === record.recordId) }));
    } else {
        res.json(error('记录不存在'));
    }
});

app.put('/api/record/:id', auth, (req, res) => {
    const record = records.find(r => r.recordId === parseInt(req.params.id) && r.userId === req.userId);
    if (record) {
        Object.assign(record, req.body, { updateTime: new Date().toISOString() });
        saveDB();
        res.json(success(record));
    } else {
        res.json(error('记录不存在或无权修改'));
    }
});

app.delete('/api/record/:id', auth, (req, res) => {
    const index = records.findIndex(r => r.recordId === parseInt(req.params.id) && r.userId === req.userId);
    if (index !== -1) {
        records.splice(index, 1);
        saveDB();
        res.json(success());
    } else {
        res.json(error('记录不存在或无权删除'));
    }
});

app.post('/api/record/:id/like', auth, (req, res) => {
    const record = records.find(r => r.recordId === parseInt(req.params.id));
    if (record) {
        record.likeCount = (record.likeCount || 0) + 1;
        saveDB();
        res.json(success());
    } else {
        res.json(error('记录不存在'));
    }
});

// Photo API
app.post('/api/photo/upload', auth, upload.single('file'), (req, res) => {
    const photo = {
        photoId: nextId.photo++,
        userId: req.userId,
        recordId: req.body.recordId ? parseInt(req.body.recordId) : null,
        filePath: '/uploads/photos/' + req.file.filename,
        originalName: req.file.originalname,
        fileSize: req.file.size,
        city: req.body.city || null,
        tags: req.body.tags || null,
        uploadTime: new Date().toISOString()
    };
    photos.unshift(photo);
    saveDB();
    res.json(success(photo));
});

app.get('/api/photo/list', auth, (req, res) => {
    const page = parseInt(req.query.page) || 1;
    const pageSize = parseInt(req.query.pageSize) || 20;
    const userPhotos = photos.filter(p => p.userId === req.userId);
    const start = (page - 1) * pageSize;
    res.json(success({ photos: userPhotos.slice(start, start + pageSize), total: userPhotos.length }));
});

app.delete('/api/photo/:id', auth, (req, res) => {
    const index = photos.findIndex(p => p.photoId === parseInt(req.params.id) && p.userId === req.userId);
    if (index !== -1) {
        photos.splice(index, 1);
        saveDB();
        res.json(success());
    } else {
        res.json(error('照片不存在或无权删除'));
    }
});

// Reminder API
app.post('/api/reminder', auth, (req, res) => {
    const reminder = {
        reminderId: nextId.reminder++,
        userId: req.userId,
        ...req.body,
        isNotified: 0,
        createTime: new Date().toISOString()
    };
    reminders.push(reminder);
    saveDB();
    res.json(success(reminder));
});

app.get('/api/reminder/list', auth, (req, res) => {
    const userReminders = reminders.filter(r => r.userId === req.userId);
    res.json(success(userReminders));
});

app.get('/api/reminder/upcoming', auth, (req, res) => {
    const days = parseInt(req.query.days) || 7;
    const now = new Date();
    const userReminders = reminders.filter(r => r.userId === req.userId).map(r => {
        const reminderDate = new Date(r.reminderDate);
        const thisYear = new Date(now.getFullYear(), reminderDate.getMonth(), reminderDate.getDate());
        if (thisYear < now && r.isRecurring) {
            thisYear.setFullYear(thisYear.getFullYear() + 1);
        }
        const diff = Math.ceil((thisYear - now) / (1000 * 60 * 60 * 24));
        return { ...r, daysUntil: diff >= 0 ? diff : (r.isRecurring ? diff + 365 : -1) };
    }).filter(r => r.daysUntil >= 0 && r.daysUntil <= days);
    res.json(success(userReminders));
});

app.put('/api/reminder/:id', auth, (req, res) => {
    const reminder = reminders.find(r => r.reminderId === parseInt(req.params.id) && r.userId === req.userId);
    if (reminder) {
        Object.assign(reminder, req.body);
        saveDB();
        res.json(success(reminder));
    } else {
        res.json(error('提醒不存在或无权修改'));
    }
});

app.delete('/api/reminder/:id', auth, (req, res) => {
    const index = reminders.findIndex(r => r.reminderId === parseInt(req.params.id) && r.userId === req.userId);
    if (index !== -1) {
        reminders.splice(index, 1);
        saveDB();
        res.json(success());
    } else {
        res.json(error('提醒不存在或无权删除'));
    }
});

// Expense API
app.post('/api/expense', auth, (req, res) => {
    const expense = {
        expenseId: nextId.expense++,
        userId: req.userId,
        amount: req.body.amount,
        category: req.body.category,
        expenseDate: req.body.expenseDate,
        description: req.body.description || null,
        photoIds: req.body.photoIds || [],
        createTime: new Date().toISOString()
    };

    // 更新照片的recordId，关联到这条记账记录
    if (expense.photoIds && expense.photoIds.length > 0) {
        expense.photoIds.forEach(photoId => {
            const photo = photos.find(p => p.photoId === photoId);
            if (photo) {
                photo.recordId = expense.expenseId;
                photo.recordType = 'expense';
            }
        });
    }

    expenses.push(expense);
    saveDB();
    res.json(success(expense));
});

app.get('/api/expense/list', auth, (req, res) => {
    const page = parseInt(req.query.page) || 1;
    const pageSize = parseInt(req.query.pageSize) || 20;
    const userExpenses = expenses.filter(e => e.userId === req.userId);
    const start = (page - 1) * pageSize;
    const paginatedExpenses = userExpenses.slice(start, start + pageSize).map(e => ({
        ...e,
        photos: (e.photoIds || []).map(id => photos.find(p => p.photoId === id)).filter(Boolean)
    }));
    res.json(success({ expenses: paginatedExpenses, total: userExpenses.length }));
});

app.get('/api/expense/statistics', auth, (req, res) => {
    const year = parseInt(req.query.year) || new Date().getFullYear();
    const month = parseInt(req.query.month) || new Date().getMonth() + 1;
    const userExpenses = expenses.filter(e => {
        if (e.userId !== req.userId) return false;
        const d = new Date(e.expenseDate);
        return d.getFullYear() === year && d.getMonth() + 1 === month;
    });
    const totalAmount = userExpenses.reduce((sum, e) => sum + parseFloat(e.amount), 0);
    const categoryMap = {};
    userExpenses.forEach(e => {
        if (!categoryMap[e.category]) {
            categoryMap[e.category] = { category: e.category, total: 0, count: 0 };
        }
        categoryMap[e.category].total += parseFloat(e.amount);
        categoryMap[e.category].count++;
    });
    res.json(success({
        year,
        month,
        totalAmount,
        categoryStats: Object.values(categoryMap).sort((a, b) => b.total - a.total)
    }));
});

app.delete('/api/expense/:id', auth, (req, res) => {
    const index = expenses.findIndex(e => e.expenseId === parseInt(req.params.id) && e.userId === req.userId);
    if (index !== -1) {
        expenses.splice(index, 1);
        saveDB();
        res.json(success());
    } else {
        res.json(error('记录不存在或无权删除'));
    }
});

// Checkin API
app.post('/api/checkin', auth, (req, res) => {
    const checkin = {
        checkinId: nextId.checkin++,
        userId: req.userId,
        cityName: req.body.cityName,
        province: req.body.province,
        checkinDate: req.body.checkinDate,
        rating: req.body.rating || 5,
        notes: req.body.notes || null,
        photoIds: req.body.photoIds || [],
        createTime: new Date().toISOString()
    };

    // 更新照片的recordId，关联到这条打卡记录
    if (checkin.photoIds && checkin.photoIds.length > 0) {
        checkin.photoIds.forEach(photoId => {
            const photo = photos.find(p => p.photoId === photoId);
            if (photo) {
                photo.recordId = checkin.checkinId;
                photo.recordType = 'checkin';
            }
        });
    }

    checkins.push(checkin);
    saveDB();
    res.json(success(checkin));
});

app.get('/api/checkin/list', auth, (req, res) => {
    const userCheckins = checkins.filter(c => c.userId === req.userId).map(c => ({
        ...c,
        photos: (c.photoIds || []).map(id => photos.find(p => p.photoId === id)).filter(Boolean)
    }));
    res.json(success(userCheckins));
});

app.get('/api/checkin/map', auth, (req, res) => {
    const userCheckins = checkins.filter(c => c.userId === req.userId);
    const provinceMap = {};
    userCheckins.forEach(c => {
        if (!provinceMap[c.province]) {
            provinceMap[c.province] = { province: c.province, checkin_count: 0 };
        }
        provinceMap[c.province].checkin_count++;
    });
    res.json(success(Object.values(provinceMap)));
});

app.delete('/api/checkin/:id', auth, (req, res) => {
    const index = checkins.findIndex(c => c.checkinId === parseInt(req.params.id) && c.userId === req.userId);
    if (index !== -1) {
        checkins.splice(index, 1);
        saveDB();
        res.json(success());
    } else {
        res.json(error('打卡记录不存在或无权删除'));
    }
});

// Food API
app.post('/api/food', auth, (req, res) => {
    const food = {
        foodId: nextId.food++,
        userId: req.userId,
        ...req.body,
        createTime: new Date().toISOString()
    };
    foods.push(food);
    saveDB();
    res.json(success(food));
});

app.get('/api/food/list', auth, (req, res) => {
    const page = parseInt(req.query.page) || 1;
    const pageSize = parseInt(req.query.pageSize) || 20;
    const userFoods = foods.filter(f => f.userId === req.userId);
    const start = (page - 1) * pageSize;
    res.json(success(userFoods.slice(start, start + pageSize)));
});

// Start server
app.listen(PORT, () => {
    console.log(`迹迹可寻后端服务已启动: http://localhost:${PORT}`);
    console.log(`测试账号: test / 123456`);
});

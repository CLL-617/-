<template>
    <div class="reminder-page">
        <div class="page-header">
            <h2>⏰ 提醒事项</h2>
            <el-button type="primary" @click="showDialog = true">
                <el-icon><Plus /></el-icon>
                添加提醒
            </el-button>
        </div>

        <div class="reminder-list">
            <div v-for="item in reminders" :key="item.reminderId" class="reminder-card card">
                <div class="reminder-main">
                    <h3>{{ item.title }}</h3>
                    <p class="reminder-date">提醒日期：{{ item.reminderDate }}</p>
                    <p v-if="item.description" class="reminder-desc">{{ item.description }}</p>
                </div>
                <div class="reminder-actions">
                    <el-tag :type="getTagType(item.daysUntil)">
                        {{ item.daysUntil <= 0 ? '已到期' : `还有 ${item.daysUntil} 天` }}
                    </el-tag>
                    <el-button type="danger" text @click="handleDelete(item)">
                        <el-icon><Delete /></el-icon>
                    </el-button>
                </div>
            </div>
        </div>

        <div v-if="reminders.length === 0" class="empty-tip">暂无提醒，去添加一个吧~</div>

        <el-dialog v-model="showDialog" title="添加提醒" width="550px">
            <el-form :model="form" :rules="rules" ref="formRef" label-width="80px">
                <el-form-item label="标题" prop="title">
                    <el-input v-model="form.title" placeholder="提醒内容" />
                </el-form-item>
                <el-form-item label="日期" prop="reminderDate">
                    <el-date-picker v-model="form.reminderDate" type="date" placeholder="选择日期" value-format="YYYY-MM-DD" style="width: 100%;" />
                </el-form-item>
                <el-form-item label="描述">
                    <el-input v-model="form.description" type="textarea" :rows="3" placeholder="补充说明（可选）" />
                </el-form-item>
            </el-form>
            <template #footer>
                <el-button @click="showDialog = false">取消</el-button>
                <el-button type="primary" @click="handleSubmit" :loading="loading">确定</el-button>
            </template>
        </el-dialog>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getUpcomingReminders, createReminder, deleteReminder } from '../api/reminder'

const reminders = ref([])
const showDialog = ref(false)
const formRef = ref(null)
const loading = ref(false)
const form = ref({ title: '', reminderDate: '', reminderType: 'custom', isRecurring: 0, description: '' })

const rules = {
    title: [{ required: true, message: '请输入标题', trigger: 'blur' }],
    reminderDate: [{ required: true, message: '请选择日期', trigger: 'change' }]
}

const getTagType = (days) => {
    if (days <= 0) return 'danger'
    if (days <= 3) return 'warning'
    return 'success'
}

const loadReminders = async () => {
    try {
        const res = await getUpcomingReminders(365)
        reminders.value = res.data
    } catch (e) {
        console.error(e)
    }
}

const handleSubmit = async () => {
    await formRef.value.validate()
    loading.value = true
    try {
        await createReminder(form.value)
        ElMessage.success('添加成功')
        showDialog.value = false
        form.value = { title: '', reminderDate: '', reminderType: 'custom', isRecurring: 0, description: '' }
        loadReminders()
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}

const handleDelete = async (item) => {
    await ElMessageBox.confirm('确定删除这个提醒吗？', '提示', { type: 'warning' })
    try {
        await deleteReminder(item.reminderId)
        ElMessage.success('已删除')
        loadReminders()
    } catch (e) {
        console.error(e)
    }
}

onMounted(loadReminders)
</script>

<style scoped>
.page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 24px;
}

.page-header h2 {
    font-size: 24px;
}

.reminder-card {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px 24px;
    margin-bottom: 16px;
}

.reminder-main h3 {
    margin: 0 0 12px;
    font-size: 18px;
}

.reminder-date {
    color: #909399;
    font-size: 15px;
    margin: 0 0 8px;
}

.reminder-desc {
    color: #606266;
    font-size: 15px;
    margin: 0;
}

.reminder-actions {
    display: flex;
    align-items: center;
    gap: 16px;
}

.empty-tip {
    text-align: center;
    padding: 60px;
    color: #909399;
    font-size: 16px;
}
</style>

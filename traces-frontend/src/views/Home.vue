<template>
    <div class="home">
        <div class="welcome-section card">
            <h2>欢迎回来，{{ userInfo.nickname || '朋友' }} 👋</h2>
            <p class="subtitle">今天也要好好记录生活呀</p>
        </div>

        <div class="quick-actions">
            <div class="action-card card" @click="showRecordDialog = true">
                <el-icon :size="32" color="#67C23A"><EditPen /></el-icon>
                <span>写记录</span>
            </div>
            <div class="action-card card" @click="router.push('/photo')">
                <el-icon :size="32" color="#409EFF"><Picture /></el-icon>
                <span>传照片</span>
            </div>
            <div class="action-card card" @click="router.push('/expense')">
                <el-icon :size="32" color="#E6A23C"><Wallet /></el-icon>
                <span>记一笔</span>
            </div>
            <div class="action-card card" @click="router.push('/checkin')">
                <el-icon :size="32" color="#F56C6C"><Location /></el-icon>
                <span>去打卡</span>
            </div>
        </div>

        <div class="section card">
            <div class="section-header">
                <h3>📅 最近提醒</h3>
                <el-button text type="primary" @click="router.push('/reminder')">查看全部</el-button>
            </div>
            <div v-if="reminders.length > 0" class="reminder-list">
                <div v-for="item in reminders" :key="item.reminderId" class="reminder-item" @click="showReminderDetail(item)">
                    <div class="reminder-info">
                        <span class="reminder-title">{{ item.title }}</span>
                        <span class="reminder-type">{{ getTypeLabel(item.reminderType) }}</span>
                    </div>
                    <el-tag :type="getTagType(item.daysUntil)" size="large">
                        {{ item.daysUntil <= 0 ? '已到期' : `还有 ${item.daysUntil} 天` }}
                    </el-tag>
                </div>
            </div>
            <div v-else class="empty-tip">暂无提醒，去添加一个吧~</div>
        </div>

        <!-- 提醒详情弹窗 -->
        <el-dialog v-model="showReminderDialog" title="提醒详情" width="500px">
            <div v-if="currentReminder" class="reminder-detail">
                <div class="reminder-detail-header">
                    <h2>{{ currentReminder.title }}</h2>
                    <el-tag :type="getTagType(currentReminder.daysUntil)" size="large">
                        {{ currentReminder.daysUntil <= 0 ? '已到期' : `还有 ${currentReminder.daysUntil} 天` }}
                    </el-tag>
                </div>
                <div class="reminder-detail-info">
                    <div class="detail-row">
                        <span class="detail-label">类型：</span>
                        <span>{{ getTypeLabel(currentReminder.reminderType) }}</span>
                    </div>
                    <div class="detail-row">
                        <span class="detail-label">日期：</span>
                        <span>{{ currentReminder.reminderDate }}</span>
                    </div>
                    <div v-if="currentReminder.isRecurring" class="detail-row">
                        <span class="detail-label">重复：</span>
                        <span>每年重复</span>
                    </div>
                    <div v-if="currentReminder.description" class="detail-row">
                        <span class="detail-label">描述：</span>
                        <span>{{ currentReminder.description }}</span>
                    </div>
                </div>
                <div class="reminder-countdown">
                    <div class="countdown-number">{{ currentReminder.daysUntil > 0 ? currentReminder.daysUntil : 0 }}</div>
                    <div class="countdown-label">{{ currentReminder.daysUntil > 0 ? '天后' : '已到期' }}</div>
                </div>
            </div>
        </el-dialog>

        <div class="section card">
            <div class="section-header">
                <h3>📝 最近动态</h3>
                <el-button text type="primary" @click="router.push('/record')">查看全部</el-button>
            </div>
            <div v-if="records.length > 0" class="record-list">
                <div v-for="item in records" :key="item.recordId" class="record-item" @click="showDetail(item)">
                    <div class="record-main">
                        <div class="record-content">{{ item.content }}</div>
                        <div v-if="item.photos && item.photos.length > 0" class="record-photos">
                            <el-image
                                v-for="(photo, index) in item.photos.slice(0, 3)"
                                :key="photo.photoId"
                                :src="getFullUrl(photo.filePath)"
                                fit="cover"
                                class="record-photo"
                            />
                            <span v-if="item.photos.length > 3" class="photo-more">+{{ item.photos.length - 3 }}</span>
                        </div>
                    </div>
                    <div class="record-meta">
                        <span>{{ formatDate(item.createTime) }}</span>
                        <span v-if="item.mood" class="mood-tag">{{ item.mood }}</span>
                        <span v-if="item.location" class="location-tag">📍 {{ item.location }}</span>
                    </div>
                </div>
            </div>
            <div v-else class="empty-tip">还没有记录，快去写一条吧~</div>
        </div>

        <!-- 记录详情弹窗 -->
        <el-dialog v-model="showDialog" title="记录详情" width="600px" class="detail-dialog">
            <div v-if="currentRecord" class="detail-content">
                <div class="detail-header">
                    <span class="detail-date">{{ formatDate(currentRecord.createTime) }}</span>
                    <span v-if="currentRecord.mood" class="mood-tag">{{ currentRecord.mood }}</span>
                </div>
                <div class="detail-text">{{ currentRecord.content }}</div>
                <div v-if="currentRecord.location" class="detail-location">
                    <el-icon><Location /></el-icon>
                    {{ currentRecord.location }}
                </div>
                <div v-if="currentRecord.photos && currentRecord.photos.length > 0" class="detail-photos">
                    <el-image
                        v-for="photo in currentRecord.photos"
                        :key="photo.photoId"
                        :src="getFullUrl(photo.filePath)"
                        :preview-src-list="currentRecord.photos.map(p => getFullUrl(p.filePath))"
                        fit="cover"
                        class="detail-photo"
                    />
                </div>
                <div class="detail-footer">
                    <span>❤️ {{ currentRecord.likeCount || 0 }} 赞</span>
                </div>
            </div>
        </el-dialog>

        <!-- 写记录弹窗 -->
        <el-dialog v-model="showRecordDialog" title="✏️ 写记录" width="600px">
            <el-form :model="recordForm" :rules="recordRules" ref="recordFormRef" label-position="top">
                <el-form-item label="内容" prop="content">
                    <el-input v-model="recordForm.content" type="textarea" :rows="6" placeholder="记录今天的心情和故事..." />
                </el-form-item>
                <el-form-item label="心情">
                    <el-select v-model="recordForm.mood" placeholder="选择今天的心情" clearable style="width: 200px;">
                        <el-option label="开心 😊" value="开心" />
                        <el-option label="平静 😌" value="平静" />
                        <el-option label="感动 🥹" value="感动" />
                        <el-option label="难过 😢" value="难过" />
                        <el-option label="兴奋 🤩" value="兴奋" />
                        <el-option label="疲惫 😩" value="疲惫" />
                    </el-select>
                </el-form-item>
                <el-form-item label="位置">
                    <el-input v-model="recordForm.location" placeholder="你现在在哪里？" prefix-icon="Location" />
                </el-form-item>
                <el-form-item label="照片">
                    <el-upload
                        :action="uploadUrl"
                        :headers="uploadHeaders"
                        :on-success="handleRecordUploadSuccess"
                        :on-remove="handleRecordRemove"
                        list-type="picture-card"
                        :limit="9"
                        :file-list="recordFileList"
                    >
                        <el-icon><Plus /></el-icon>
                    </el-upload>
                </el-form-item>
            </el-form>
            <template #footer>
                <el-button @click="showRecordDialog = false">取消</el-button>
                <el-button type="primary" @click="handleRecordSubmit" :loading="recordLoading">发布记录</el-button>
            </template>
        </el-dialog>
    </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { getProfile } from '../api/user'
import { getRecords, createRecord } from '../api/record'
import { getUpcomingReminders } from '../api/reminder'
import { getFullUrl, API_BASE_URL } from '../api/config'

const uploadUrl = computed(() => API_BASE_URL + '/api/photo/upload')

const router = useRouter()
const userInfo = ref({})
const reminders = ref([])
const records = ref([])
const showDialog = ref(false)
const currentRecord = ref(null)
const showReminderDialog = ref(false)
const currentReminder = ref(null)

// 写记录弹窗相关
const showRecordDialog = ref(false)
const recordFormRef = ref(null)
const recordLoading = ref(false)
const recordForm = ref({ content: '', mood: '', location: '', photoIds: [] })
const recordFileList = ref([])
const uploadHeaders = { Authorization: `Bearer ${localStorage.getItem('token')}` }

const recordRules = {
    content: [{ required: true, message: '请输入记录内容', trigger: 'blur' }]
}

const formatDate = (dateStr) => {
    if (!dateStr) return ''
    return dateStr.substring(0, 10)
}

const showDetail = (record) => {
    currentRecord.value = record
    showDialog.value = true
}

const showReminderDetail = (reminder) => {
    currentReminder.value = reminder
    showReminderDialog.value = true
}

const handleRecordUploadSuccess = (res) => {
    if (res.data && res.data.photoId) {
        recordForm.value.photoIds.push(res.data.photoId)
    }
}

const handleRecordRemove = (file) => {
    const index = recordForm.value.photoIds.findIndex(id => id === file.photoId)
    if (index !== -1) {
        recordForm.value.photoIds.splice(index, 1)
    }
}

const handleRecordSubmit = async () => {
    await recordFormRef.value.validate()
    recordLoading.value = true
    try {
        await createRecord(recordForm.value)
        ElMessage.success('发布成功')
        showRecordDialog.value = false
        recordForm.value = { content: '', mood: '', location: '', photoIds: [] }
        recordFileList.value = []
        // 刷新记录列表
        const recordRes = await getRecords(1, 5)
        records.value = recordRes.data.records
    } catch (e) {
        console.error(e)
    } finally {
        recordLoading.value = false
    }
}

const getTypeLabel = (type) => {
    const typeMap = {
        'birthday': '🎂 生日',
        'anniversary': '💕 纪念日',
        'custom': '📌 自定义'
    }
    return typeMap[type] || '📌 自定义'
}

const getTagType = (days) => {
    if (days <= 0) return 'danger'
    if (days <= 3) return 'warning'
    if (days <= 7) return 'success'
    return 'info'
}

onMounted(async () => {
    try {
        const [profileRes, reminderRes, recordRes] = await Promise.all([
            getProfile(),
            getUpcomingReminders(7),
            getRecords(1, 5)
        ])
        userInfo.value = profileRes.data
        reminders.value = reminderRes.data
        records.value = recordRes.data.records
    } catch (e) {
        console.error(e)
    }
})
</script>

<style scoped>
.home {
    max-width: 1000px;
    margin: 0 auto;
}

.welcome-section {
    text-align: center;
    padding: 40px;
}

.welcome-section h2 {
    font-size: 28px;
    margin-bottom: 12px;
}

.subtitle {
    color: #909399;
    font-size: 18px;
}

.quick-actions {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
    margin-bottom: 24px;
}

.action-card {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 12px;
    padding: 28px;
    cursor: pointer;
    transition: transform 0.3s;
}

.action-card:hover {
    transform: translateY(-4px);
}

.section h3 {
    margin-bottom: 20px;
    font-size: 20px;
}

.section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
}

.section-header h3 {
    margin-bottom: 0;
}

.reminder-item, .record-item {
    padding: 16px;
    margin: 0 -16px;
    border-radius: 8px;
    cursor: pointer;
    transition: background-color 0.2s;
}

.reminder-item:hover, .record-item:hover {
    background-color: #f5f7fa;
}

.reminder-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.reminder-info {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.reminder-title {
    font-size: 16px;
    font-weight: 500;
}

.reminder-type {
    font-size: 13px;
    color: #909399;
}

.record-main {
    margin-bottom: 12px;
}

.record-content {
    line-height: 1.8;
    font-size: 16px;
    margin-bottom: 12px;
}

.record-photos {
    display: flex;
    gap: 8px;
    align-items: center;
}

.record-photo {
    width: 60px;
    height: 60px;
    border-radius: 8px;
}

.photo-more {
    color: #909399;
    font-size: 14px;
}

.record-meta {
    display: flex;
    gap: 16px;
    align-items: center;
    color: #909399;
    font-size: 14px;
}

.mood-tag {
    background: #F0F9EB;
    color: #67C23A;
    padding: 4px 12px;
    border-radius: 12px;
    font-size: 12px;
}

.location-tag {
    font-size: 13px;
}

.empty-tip {
    text-align: center;
    color: #909399;
    padding: 40px;
    font-size: 16px;
}

/* 详情弹窗样式 */
.detail-content {
    padding: 10px 0;
}

.detail-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 20px;
}

.detail-date {
    color: #909399;
    font-size: 16px;
}

.detail-text {
    font-size: 18px;
    line-height: 1.8;
    margin-bottom: 20px;
    white-space: pre-wrap;
}

.detail-location {
    display: flex;
    align-items: center;
    gap: 8px;
    color: #909399;
    font-size: 15px;
    margin-bottom: 20px;
}

.detail-photos {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-bottom: 20px;
}

.detail-photo {
    width: 100%;
    height: 150px;
    border-radius: 12px;
}

.detail-footer {
    color: #909399;
    font-size: 16px;
    padding-top: 16px;
    border-top: 1px solid #EBEEF5;
}

/* 提醒详情弹窗样式 */
.reminder-detail {
    padding: 10px 0;
}

.reminder-detail-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 24px;
}

.reminder-detail-header h2 {
    font-size: 24px;
    margin: 0;
}

.reminder-detail-info {
    margin-bottom: 24px;
}

.detail-row {
    display: flex;
    margin-bottom: 12px;
    font-size: 16px;
}

.detail-label {
    color: #909399;
    width: 80px;
    flex-shrink: 0;
}

.reminder-countdown {
    text-align: center;
    padding: 24px;
    background: linear-gradient(135deg, #67C23A 0%, #409EFF 100%);
    border-radius: 16px;
    color: white;
}

.countdown-number {
    font-size: 48px;
    font-weight: bold;
    margin-bottom: 8px;
}

.countdown-label {
    font-size: 18px;
    opacity: 0.9;
}
</style>

<template>
    <div class="record-page">
        <div class="page-header">
            <h2>📝 生活记录</h2>
            <el-button type="primary" @click="showDialog = true">
                <el-icon><Plus /></el-icon>
                写记录
            </el-button>
        </div>

        <div class="timeline">
            <div v-for="item in records" :key="item.recordId" class="timeline-item card">
                <div class="record-header">
                    <span class="record-date">{{ formatDate(item.createTime) }}</span>
                    <span v-if="item.mood" class="record-mood">{{ item.mood }}</span>
                </div>
                <div class="record-content">{{ item.content }}</div>
                <div v-if="item.photos && item.photos.length > 0" class="record-photos">
                    <el-image
                        v-for="photo in item.photos"
                        :key="photo.photoId"
                        :src="getFullUrl(photo.filePath)"
                        :preview-src-list="item.photos.map(p => getFullUrl(p.filePath))"
                        fit="cover"
                        class="photo-item"
                    />
                </div>
                <div class="record-footer">
                    <span v-if="item.location" class="location">
                        <el-icon><Location /></el-icon>
                        {{ item.location }}
                    </span>
                    <div class="record-actions">
                        <span class="like-btn" @click="handleLike(item)">
                            ❤️ {{ item.likeCount || 0 }}
                        </span>
                        <el-button type="danger" text size="small" @click="handleDelete(item)">
                            <el-icon><Delete /></el-icon>
                        </el-button>
                    </div>
                </div>
            </div>
        </div>

        <div v-if="loading" class="loading-tip">加载中...</div>
        <div v-if="!loading && records.length === 0" class="empty-tip">
            还没有记录，快去写一条吧~
        </div>

        <!-- 写记录弹窗 -->
        <el-dialog v-model="showDialog" title="✏️ 写记录" width="600px">
            <el-form :model="form" :rules="rules" ref="formRef" label-position="top">
                <el-form-item label="内容" prop="content">
                    <el-input v-model="form.content" type="textarea" :rows="6" placeholder="记录今天的心情和故事..." />
                </el-form-item>
                <el-form-item label="心情">
                    <el-select v-model="form.mood" placeholder="选择今天的心情" clearable style="width: 200px;">
                        <el-option label="开心 😊" value="开心" />
                        <el-option label="平静 😌" value="平静" />
                        <el-option label="感动 🥹" value="感动" />
                        <el-option label="难过 😢" value="难过" />
                        <el-option label="兴奋 🤩" value="兴奋" />
                        <el-option label="疲惫 😩" value="疲惫" />
                    </el-select>
                </el-form-item>
                <el-form-item label="位置">
                    <el-input v-model="form.location" placeholder="你现在在哪里？" prefix-icon="Location" />
                </el-form-item>
                <el-form-item label="照片">
                    <el-upload
                        :action="uploadUrl"
                        :headers="uploadHeaders"
                        :on-success="handleUploadSuccess"
                        :on-remove="handleRemove"
                        list-type="picture-card"
                        :limit="9"
                        :file-list="fileList"
                    >
                        <el-icon><Plus /></el-icon>
                    </el-upload>
                </el-form-item>
            </el-form>
            <template #footer>
                <el-button @click="showDialog = false">取消</el-button>
                <el-button type="primary" @click="handleSubmit" :loading="submitLoading">发布记录</el-button>
            </template>
        </el-dialog>
    </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getRecords, createRecord, likeRecord, deleteRecord } from '../api/record'
import { getFullUrl, API_BASE_URL } from '../api/config'

const uploadUrl = computed(() => API_BASE_URL + '/api/photo/upload')

const records = ref([])
const loading = ref(false)
const showDialog = ref(false)
const formRef = ref(null)
const submitLoading = ref(false)
const form = ref({ content: '', mood: '', location: '', photoIds: [] })
const fileList = ref([])
const uploadHeaders = { Authorization: `Bearer ${localStorage.getItem('token')}` }

const rules = {
    content: [{ required: true, message: '请输入记录内容', trigger: 'blur' }]
}

const formatDate = (dateStr) => {
    if (!dateStr) return ''
    return dateStr.substring(0, 10)
}

const loadRecords = async () => {
    loading.value = true
    try {
        const res = await getRecords(1, 50)
        records.value = res.data.records
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}

const handleUploadSuccess = (res) => {
    if (res.data && res.data.photoId) {
        form.value.photoIds.push(res.data.photoId)
    }
}

const handleRemove = (file) => {
    const index = form.value.photoIds.findIndex(id => id === file.photoId)
    if (index !== -1) {
        form.value.photoIds.splice(index, 1)
    }
}

const handleSubmit = async () => {
    await formRef.value.validate()
    submitLoading.value = true
    try {
        await createRecord(form.value)
        ElMessage.success('发布成功')
        showDialog.value = false
        form.value = { content: '', mood: '', location: '', photoIds: [] }
        fileList.value = []
        loadRecords()
    } catch (e) {
        console.error(e)
    } finally {
        submitLoading.value = false
    }
}

const handleLike = async (record) => {
    try {
        await likeRecord(record.recordId)
        record.likeCount = (record.likeCount || 0) + 1
    } catch (e) {
        console.error(e)
    }
}

const handleDelete = async (record) => {
    await ElMessageBox.confirm('确定删除这条记录吗？', '提示', { type: 'warning' })
    try {
        await deleteRecord(record.recordId)
        ElMessage.success('已删除')
        loadRecords()
    } catch (e) {
        console.error(e)
    }
}

onMounted(loadRecords)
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

.timeline-item {
    margin-bottom: 20px;
}

.record-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;
}

.record-date {
    color: #909399;
    font-size: 16px;
}

.record-mood {
    background: #F0F9EB;
    color: #67C23A;
    padding: 8px 16px;
    border-radius: 16px;
    font-size: 14px;
}

.record-content {
    line-height: 1.8;
    margin-bottom: 16px;
    font-size: 16px;
}

.record-photos {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    margin-bottom: 16px;
}

.photo-item {
    width: 150px;
    height: 150px;
    border-radius: 12px;
}

.record-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #909399;
    font-size: 14px;
}

.location {
    display: flex;
    align-items: center;
    gap: 8px;
}

.like-btn {
    cursor: pointer;
    transition: transform 0.3s;
    font-size: 16px;
}

.like-btn:hover {
    transform: scale(1.2);
}

.record-actions {
    display: flex;
    align-items: center;
    gap: 12px;
}

.loading-tip, .empty-tip {
    text-align: center;
    padding: 60px;
    color: #909399;
    font-size: 16px;
}
</style>

<template>
    <div class="photo-page">
        <div class="page-header">
            <h2>📷 照片墙</h2>
            <el-upload
                :action="uploadUrl"
                :headers="uploadHeaders"
                :on-success="handleUploadSuccess"
                :show-file-list="false"
            >
                <el-button type="primary">
                    <el-icon><Upload /></el-icon>
                    上传照片
                </el-button>
            </el-upload>
        </div>

        <div class="photo-grid" v-if="photos.length > 0">
            <div v-for="photo in photos" :key="photo.photoId" class="photo-card card">
                <el-image
                    :src="getFullUrl(photo.filePath)"
                    :preview-src-list="photos.map(p => getFullUrl(p.filePath))"
                    fit="cover"
                    class="photo-img"
                />
                <div class="photo-info">
                    <span class="photo-date">{{ formatDate(photo.createTime) }}</span>
                    <el-button type="danger" text size="small" @click="handleDelete(photo)">
                        <el-icon><Delete /></el-icon>
                    </el-button>
                </div>
            </div>
        </div>

        <div v-else class="empty-tip">还没有照片，上传第一张吧~</div>
    </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getPhotos, deletePhoto } from '../api/photo'
import { getFullUrl, API_BASE_URL } from '../api/config'

const uploadUrl = computed(() => API_BASE_URL + '/api/photo/upload')

const photos = ref([])
const uploadHeaders = { Authorization: `Bearer ${localStorage.getItem('token')}` }

const formatDate = (dateStr) => {
    if (!dateStr) return ''
    return dateStr.substring(0, 10)
}

const loadPhotos = async () => {
    try {
        const res = await getPhotos(1, 50)
        photos.value = res.data.photos || []
    } catch (e) {
        console.error(e)
    }
}

const handleUploadSuccess = () => {
    ElMessage.success('上传成功')
    loadPhotos()
}

const handleDelete = async (photo) => {
    await ElMessageBox.confirm('确定删除这张照片吗？', '提示', { type: 'warning' })
    try {
        await deletePhoto(photo.photoId)
        ElMessage.success('已删除')
        loadPhotos()
    } catch (e) {
        console.error(e)
    }
}

onMounted(loadPhotos)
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

.photo-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 20px;
}

.photo-card {
    overflow: hidden;
}

.photo-img {
    width: 100%;
    height: 250px;
}

.photo-info {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 16px;
}

.photo-date {
    color: #909399;
    font-size: 14px;
}

.empty-tip {
    text-align: center;
    padding: 60px;
    color: #909399;
    font-size: 16px;
}
</style>

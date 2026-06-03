<template>
    <div class="record-create">
        <div class="page-header">
            <h2>✏️ 写记录</h2>
        </div>
        <div class="form-card card">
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
                        list-type="picture-card"
                        :limit="9"
                    >
                        <el-icon><Plus /></el-icon>
                    </el-upload>
                </el-form-item>
                <el-form-item>
                    <el-button type="primary" @click="handleSubmit" :loading="loading" size="large">
                        发布记录
                    </el-button>
                    <el-button @click="router.back()" size="large">取消</el-button>
                </el-form-item>
            </el-form>
        </div>
    </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { createRecord } from '../api/record'
import { API_BASE_URL } from '../api/config'

const uploadUrl = computed(() => API_BASE_URL + '/api/photo/upload')

const router = useRouter()
const formRef = ref(null)
const loading = ref(false)
const form = ref({ content: '', mood: '', location: '', photoIds: [] })

const uploadHeaders = { Authorization: `Bearer ${localStorage.getItem('token')}` }

const rules = {
    content: [{ required: true, message: '请输入记录内容', trigger: 'blur' }]
}

const handleUploadSuccess = (res) => {
    if (res.data && res.data.photoId) {
        form.value.photoIds.push(res.data.photoId)
    }
}

const handleSubmit = async () => {
    await formRef.value.validate()
    loading.value = true
    try {
        await createRecord(form.value)
        ElMessage.success('发布成功')
        router.push('/record')
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}
</script>

<style scoped>
.record-create {
    max-width: 800px;
    margin: 0 auto;
}

.page-header {
    margin-bottom: 24px;
}

.page-header h2 {
    font-size: 24px;
}

.form-card {
    padding: 32px;
}
</style>

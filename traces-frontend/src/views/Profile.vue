<template>
    <div class="profile-page">
        <div class="page-header">
            <h2>👤 个人中心</h2>
        </div>

        <div class="profile-card card">
            <div class="avatar-section">
                <el-avatar :size="100" :src="userInfo.avatar || defaultAvatar" />
                <h2>{{ userInfo.nickname || userInfo.username }}</h2>
                <p class="user-id">@{{ userInfo.username }}</p>
            </div>

            <el-divider />

            <el-form :model="form" label-width="80px" class="profile-form">
                <el-form-item label="昵称">
                    <el-input v-model="form.nickname" placeholder="设置昵称" />
                </el-form-item>
                <el-form-item label="头像URL">
                    <el-input v-model="form.avatar" placeholder="输入头像图片链接" />
                </el-form-item>
                <el-form-item>
                    <el-button type="primary" @click="handleUpdate" :loading="loading">保存修改</el-button>
                </el-form-item>
            </el-form>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getProfile, updateProfile } from '../api/user'

const userInfo = ref({})
const loading = ref(false)
const form = ref({ nickname: '', avatar: '' })
const defaultAvatar = 'https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png'

onMounted(async () => {
    try {
        const res = await getProfile()
        userInfo.value = res.data
        form.value.nickname = res.data.nickname || ''
        form.value.avatar = res.data.avatar || ''
    } catch (e) {
        console.error(e)
    }
})

const handleUpdate = async () => {
    loading.value = true
    try {
        await updateProfile(form.value)
        ElMessage.success('保存成功')
        const res = await getProfile()
        userInfo.value = res.data
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}
</script>

<style scoped>
.page-header {
    margin-bottom: 24px;
}

.page-header h2 {
    font-size: 24px;
}

.profile-card {
    max-width: 600px;
    margin: 0 auto;
    padding: 40px;
}

.avatar-section {
    text-align: center;
    margin-bottom: 24px;
}

.avatar-section h2 {
    margin: 20px 0 8px;
    font-size: 24px;
}

.user-id {
    color: #909399;
    font-size: 16px;
    margin: 0;
}

.profile-form {
    margin-top: 24px;
}
</style>

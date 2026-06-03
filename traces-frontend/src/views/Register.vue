<template>
    <div class="register-container">
        <div class="register-card">
            <div class="register-header">
                <span class="logo-icon">🌿</span>
                <h1>注册账号</h1>
                <p>加入迹迹可寻，记录美好生活</p>
            </div>
            <el-form :model="form" :rules="rules" ref="formRef" class="register-form">
                <el-form-item prop="username">
                    <el-input v-model="form.username" placeholder="请输入用户名" prefix-icon="User" size="large" />
                </el-form-item>
                <el-form-item prop="nickname">
                    <el-input v-model="form.nickname" placeholder="请输入昵称" prefix-icon="UserFilled" size="large" />
                </el-form-item>
                <el-form-item prop="password">
                    <el-input v-model="form.password" type="password" placeholder="请输入密码" prefix-icon="Lock" size="large" show-password />
                </el-form-item>
                <el-form-item prop="confirmPassword">
                    <el-input v-model="form.confirmPassword" type="password" placeholder="请确认密码" prefix-icon="Lock" size="large" show-password />
                </el-form-item>
                <el-form-item>
                    <el-button type="primary" @click="handleRegister" :loading="loading" size="large" class="register-btn">
                        注册
                    </el-button>
                </el-form-item>
                <div class="register-footer">
                    已有账号？<router-link to="/login">去登录</router-link>
                </div>
            </el-form>
        </div>
    </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { register } from '../api/user'

const router = useRouter()
const formRef = ref(null)
const loading = ref(false)
const form = ref({ username: '', nickname: '', password: '', confirmPassword: '' })

const validateConfirmPassword = (rule, value, callback) => {
    if (value !== form.value.password) {
        callback(new Error('两次输入的密码不一致'))
    } else {
        callback()
    }
}

const rules = {
    username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
    nickname: [{ required: true, message: '请输入昵称', trigger: 'blur' }],
    password: [{ required: true, message: '请输入密码', trigger: 'blur' }, { min: 6, message: '密码至少6位', trigger: 'blur' }],
    confirmPassword: [{ required: true, message: '请确认密码', trigger: 'blur' }, { validator: validateConfirmPassword, trigger: 'blur' }]
}

const handleRegister = async () => {
    await formRef.value.validate()
    loading.value = true
    try {
        await register({ username: form.value.username, nickname: form.value.nickname, password: form.value.password })
        ElMessage.success('注册成功，请登录')
        router.push('/login')
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}
</script>

<style scoped>
.register-container {
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
}

.register-card {
    background: rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(60px) saturate(200%);
    -webkit-backdrop-filter: blur(60px) saturate(200%);
    border-radius: 32px;
    padding: 48px;
    width: 440px;
    border: 1px solid rgba(255, 255, 255, 0.25);
    box-shadow:
        0 32px 80px rgba(0, 0, 0, 0.15),
        inset 0 1px 0 rgba(255, 255, 255, 0.4),
        inset 0 -1px 0 rgba(255, 255, 255, 0.1);
    position: relative;
    z-index: 1;
}

.register-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1px;
    background: linear-gradient(90deg,
        transparent 0%,
        rgba(255, 255, 255, 0.6) 20%,
        rgba(255, 255, 255, 0.8) 50%,
        rgba(255, 255, 255, 0.6) 80%,
        transparent 100%
    );
    border-radius: 32px 32px 0 0;
}

.register-header {
    text-align: center;
    margin-bottom: 36px;
}

.logo-icon {
    font-size: 64px;
    filter: drop-shadow(0 8px 20px rgba(0, 0, 0, 0.2));
    animation: float 3s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-8px); }
}

.register-header h1 {
    font-size: 32px;
    color: #FFFFFF;
    margin: 16px 0 8px;
    font-weight: 700;
    text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
}

.register-header p {
    color: rgba(255, 255, 255, 0.7);
    font-size: 16px;
}

.register-btn {
    width: 100%;
    height: 48px;
    font-size: 16px;
    background: rgba(99, 102, 241, 0.8) !important;
    backdrop-filter: blur(10px) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    border-radius: 14px !important;
    font-weight: 600 !important;
    color: #FFFFFF !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 16px rgba(99, 102, 241, 0.3) !important;
}

.register-btn:hover {
    background: rgba(79, 70, 229, 0.9) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(99, 102, 241, 0.4) !important;
}

.register-footer {
    text-align: center;
    color: rgba(255, 255, 255, 0.7);
    font-size: 14px;
    margin-top: 20px;
}

.register-footer a {
    color: #FFFFFF;
    text-decoration: none;
    font-weight: 600;
    text-shadow: 0 1px 4px rgba(0, 0, 0, 0.2);
}

.register-footer a:hover {
    opacity: 0.9;
}
</style>

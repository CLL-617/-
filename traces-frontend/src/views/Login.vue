<template>
    <div class="login-container">
        <div class="login-card">
            <div class="login-header">
                <span class="logo-icon">🌿</span>
                <h1>迹迹可寻</h1>
                <p>记录生活中的每一帧</p>
            </div>
            <el-form :model="form" :rules="rules" ref="formRef" class="login-form">
                <el-form-item prop="username">
                    <el-input v-model="form.username" placeholder="请输入用户名" prefix-icon="User" size="large" />
                </el-form-item>
                <el-form-item prop="password">
                    <el-input v-model="form.password" type="password" placeholder="请输入密码" prefix-icon="Lock" size="large" show-password />
                </el-form-item>
                <el-form-item>
                    <el-button type="primary" @click="handleLogin" :loading="loading" size="large" class="login-btn">
                        登录
                    </el-button>
                </el-form-item>
                <div class="login-footer">
                    还没有账号？<router-link to="/register">立即注册</router-link>
                </div>
            </el-form>
        </div>
    </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { login } from '../api/user'

const router = useRouter()
const formRef = ref(null)
const loading = ref(false)
const form = ref({ username: '', password: '' })

const rules = {
    username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
    password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}

const handleLogin = async () => {
    await formRef.value.validate()
    loading.value = true
    try {
        const res = await login(form.value)
        localStorage.setItem('token', res.data.token)
        ElMessage.success('登录成功')
        router.push('/')
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}
</script>

<style scoped>
.login-container {
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
}

.login-card {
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

.login-card::before {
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

.login-header {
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

.login-header h1 {
    font-size: 32px;
    color: #FFFFFF;
    margin: 16px 0 8px;
    font-weight: 700;
    text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
}

.login-header p {
    color: rgba(255, 255, 255, 0.7);
    font-size: 16px;
}

.login-btn {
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

.login-btn:hover {
    background: rgba(79, 70, 229, 0.9) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(99, 102, 241, 0.4) !important;
}

.login-footer {
    text-align: center;
    color: rgba(255, 255, 255, 0.7);
    font-size: 14px;
    margin-top: 20px;
}

.login-footer a {
    color: #FFFFFF;
    text-decoration: none;
    font-weight: 600;
    text-shadow: 0 1px 4px rgba(0, 0, 0, 0.2);
}

.login-footer a:hover {
    opacity: 0.9;
}

.login-footer a {
    color: #67C23A;
    text-decoration: none;
    font-weight: 500;
}
</style>

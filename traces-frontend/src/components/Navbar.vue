<template>
    <div class="navbar">
        <div class="navbar-content">
            <div class="logo" @click="router.push('/')">
                <span class="logo-icon">🌿</span>
                <span class="logo-text">迹迹可寻</span>
            </div>
            <div class="nav-links">
                <router-link to="/" class="nav-item">
                    <el-icon><HomeFilled /></el-icon>
                    <span>首页</span>
                </router-link>
                <router-link to="/record" class="nav-item">
                    <el-icon><EditPen /></el-icon>
                    <span>记录</span>
                </router-link>
                <router-link to="/photo" class="nav-item">
                    <el-icon><Picture /></el-icon>
                    <span>照片</span>
                </router-link>
                <router-link to="/reminder" class="nav-item">
                    <el-icon><AlarmClock /></el-icon>
                    <span>提醒</span>
                </router-link>
                <router-link to="/expense" class="nav-item">
                    <el-icon><Wallet /></el-icon>
                    <span>记账</span>
                </router-link>
                <router-link to="/checkin" class="nav-item">
                    <el-icon><Location /></el-icon>
                    <span>打卡</span>
                </router-link>
            </div>
            <div class="user-info">
                <el-dropdown>
                    <el-avatar :size="44" :src="userInfo.avatar || defaultAvatar" />
                    <template #dropdown>
                        <el-dropdown-menu>
                            <el-dropdown-item @click="router.push('/profile')">个人中心</el-dropdown-item>
                            <el-dropdown-item @click="handleLogout">退出登录</el-dropdown-item>
                        </el-dropdown-menu>
                    </template>
                </el-dropdown>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getProfile } from '../api/user'

const router = useRouter()
const userInfo = ref({})
const defaultAvatar = 'https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png'

onMounted(async () => {
    try {
        const res = await getProfile()
        userInfo.value = res.data
    } catch (e) {
        console.error(e)
    }
})

const handleLogout = () => {
    localStorage.removeItem('token')
    router.push('/login')
}
</script>

<style scoped>
.navbar {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    height: 72px;
    background: rgba(255, 255, 255, 0.1);
    backdrop-filter: blur(40px) saturate(180%);
    -webkit-backdrop-filter: blur(40px) saturate(180%);
    border-bottom: 1px solid rgba(255, 255, 255, 0.2);
    box-shadow:
        0 4px 24px rgba(0, 0, 0, 0.1),
        inset 0 1px 0 rgba(255, 255, 255, 0.3);
    z-index: 1000;
}

.navbar-content {
    max-width: 1400px;
    margin: 0 auto;
    padding: 0 32px;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.logo {
    display: flex;
    align-items: center;
    cursor: pointer;
    transition: transform 0.3s ease;
}

.logo:hover {
    transform: scale(1.05);
}

.logo-icon {
    font-size: 32px;
    margin-right: 10px;
    filter: drop-shadow(0 2px 8px rgba(0, 0, 0, 0.2));
}

.logo-text {
    font-size: 22px;
    font-weight: 700;
    color: #FFFFFF;
    text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
}

.nav-links {
    display: flex;
    gap: 4px;
}

.nav-item {
    display: flex;
    align-items: center;
    gap: 6px;
    text-decoration: none;
    color: rgba(255, 255, 255, 0.7);
    font-size: 14px;
    font-weight: 500;
    padding: 8px 16px;
    border-radius: 12px;
    transition: all 0.3s ease;
}

.nav-item:hover {
    color: #FFFFFF;
    background: rgba(255, 255, 255, 0.15);
}

.nav-item.router-link-active {
    color: #FFFFFF;
    background: rgba(255, 255, 255, 0.2);
    font-weight: 600;
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}

.nav-item .el-icon {
    font-size: 18px;
}

.user-info {
    display: flex;
    align-items: center;
}
</style>

import axios from 'axios'
import { ElMessage } from 'element-plus'
import router from '../router'
import { API_BASE_URL } from './config'

// 开发环境用 vite proxy，生产环境直接请求后端
const isDev = import.meta.env.DEV
const request = axios.create({
    baseURL: isDev ? '/api' : API_BASE_URL + '/api',
    timeout: 10000
})

request.interceptors.request.use(
    config => {
        const token = localStorage.getItem('token')
        if (token) {
            config.headers['Authorization'] = `Bearer ${token}`
        }
        return config
    },
    error => {
        return Promise.reject(error)
    }
)

request.interceptors.response.use(
    response => {
        const res = response.data
        if (res.code !== 200) {
            ElMessage.error(res.message || '请求失败')
            if (res.code === 401) {
                localStorage.removeItem('token')
                router.push('/login')
            }
            return Promise.reject(new Error(res.message))
        }
        return res
    },
    error => {
        ElMessage.error(error.message || '网络错误')
        return Promise.reject(error)
    }
)

export default request

// API配置
export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

// 获取完整的图片URL
export const getFullUrl = (path) => {
    if (!path) return ''
    if (path.startsWith('http')) return path
    return API_BASE_URL + path
}

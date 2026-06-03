<template>
    <div class="expense-page">
        <div class="page-header">
            <h2>💰 记账本</h2>
            <el-button type="primary" @click="showDialog = true">
                <el-icon><Plus /></el-icon>
                记一笔
            </el-button>
        </div>

        <div class="stats-section card" v-if="stats">
            <h3>📊 本月统计</h3>
            <div class="stats-grid">
                <div class="stat-item">
                    <span class="stat-label">本月支出</span>
                    <span class="stat-value expense">¥{{ stats.totalAmount?.toFixed(2) || '0.00' }}</span>
                </div>
                <div class="stat-item">
                    <span class="stat-label">记录笔数</span>
                    <span class="stat-value">{{ stats.categoryStats?.length || 0 }} 类</span>
                </div>
                <div class="stat-item">
                    <span class="stat-label">最大分类</span>
                    <span class="stat-value">{{ stats.categoryStats?.[0]?.category || '-' }}</span>
                </div>
            </div>
        </div>

        <div class="expense-list">
            <div v-for="item in expenses" :key="item.expenseId" class="expense-card card" @click="showDetail(item)">
                <div class="expense-main">
                    <div class="expense-info">
                        <span class="expense-category">{{ item.category }}</span>
                        <span class="expense-desc">{{ item.description || '-' }}</span>
                    </div>
                    <div v-if="item.photos && item.photos.length > 0" class="expense-photos">
                        <el-image
                            v-for="(photo, index) in item.photos.slice(0, 3)"
                            :key="photo.photoId"
                            :src="getFullUrl(photo.filePath)"
                            fit="cover"
                            class="expense-photo"
                        />
                        <span v-if="item.photos.length > 3" class="photo-more">+{{ item.photos.length - 3 }}</span>
                    </div>
                </div>
                <div class="expense-right">
                    <div class="expense-amount-row">
                        <span class="expense-amount">¥{{ item.amount?.toFixed(2) }}</span>
                        <el-button type="danger" text size="small" @click.stop="handleDelete(item)">
                            <el-icon><Delete /></el-icon>
                        </el-button>
                    </div>
                    <span class="expense-date">{{ item.expenseDate || formatDate(item.createTime) }}</span>
                </div>
            </div>
        </div>

        <div v-if="expenses.length === 0" class="empty-tip">还没有记账记录，开始记一笔吧~</div>

        <!-- 记账详情弹窗 -->
        <el-dialog v-model="showDetailDialog" title="消费详情" width="500px" class="detail-dialog">
            <div v-if="currentExpense" class="detail-content">
                <div class="detail-header">
                    <div class="detail-category">
                        <span class="category-icon">{{ getCategoryIcon(currentExpense.category) }}</span>
                        <span class="category-name">{{ currentExpense.category }}</span>
                    </div>
                    <span class="detail-amount">¥{{ currentExpense.amount?.toFixed(2) }}</span>
                </div>

                <div class="detail-info">
                    <div class="info-item">
                        <span class="info-label">📅 日期</span>
                        <span class="info-value">{{ currentExpense.expenseDate || formatDate(currentExpense.createTime) }}</span>
                    </div>
                    <div v-if="currentExpense.description" class="info-item">
                        <span class="info-label">📝 备注</span>
                        <span class="info-value">{{ currentExpense.description }}</span>
                    </div>
                </div>

                <div v-if="currentExpense.photos && currentExpense.photos.length > 0" class="detail-photos">
                    <h4>📷 照片</h4>
                    <div class="photos-grid">
                        <el-image
                            v-for="photo in currentExpense.photos"
                            :key="photo.photoId"
                            :src="getFullUrl(photo.filePath)"
                            :preview-src-list="currentExpense.photos.map(p => getFullUrl(p.filePath))"
                            fit="cover"
                            class="detail-photo"
                        />
                    </div>
                </div>
            </div>
        </el-dialog>

        <el-dialog v-model="showDialog" title="记一笔" width="550px">
            <el-form :model="form" :rules="rules" ref="formRef" label-width="80px">
                <el-form-item label="金额" prop="amount">
                    <el-input-number v-model="form.amount" :min="0.01" :precision="2" style="width: 100%;" />
                </el-form-item>
                <el-form-item label="分类" prop="category">
                    <el-select v-model="form.category" placeholder="选择分类" style="width: 100%;">
                        <el-option v-for="cat in categories" :key="cat" :label="cat" :value="cat" />
                    </el-select>
                </el-form-item>
                <el-form-item label="日期" prop="expenseDate">
                    <el-date-picker v-model="form.expenseDate" type="date" placeholder="选择日期" value-format="YYYY-MM-DD" style="width: 100%;" />
                </el-form-item>
                <el-form-item label="备注">
                    <el-input v-model="form.description" placeholder="备注信息（可选）" />
                </el-form-item>
                <el-form-item label="图片">
                    <el-upload
                        :action="uploadUrl"
                        :headers="uploadHeaders"
                        :on-success="handleUploadSuccess"
                        :on-remove="handleRemove"
                        list-type="picture-card"
                        :limit="3"
                        :file-list="fileList"
                    >
                        <el-icon><Plus /></el-icon>
                    </el-upload>
                </el-form-item>
            </el-form>
            <template #footer>
                <el-button @click="showDialog = false">取消</el-button>
                <el-button type="primary" @click="handleSubmit" :loading="loading">确定</el-button>
            </template>
        </el-dialog>
    </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getExpenses, createExpense, getStatistics, deleteExpense } from '../api/expense'
import { getFullUrl, API_BASE_URL } from '../api/config'

const uploadUrl = computed(() => API_BASE_URL + '/api/photo/upload')

const expenses = ref([])
const stats = ref(null)
const showDialog = ref(false)
const showDetailDialog = ref(false)
const currentExpense = ref(null)
const formRef = ref(null)
const loading = ref(false)
const form = ref({ amount: 0, category: '', expenseDate: new Date().toISOString().substring(0, 10), description: '', photoIds: [] })
const fileList = ref([])
const uploadHeaders = { Authorization: `Bearer ${localStorage.getItem('token')}` }

const categories = ['餐饮', '交通', '购物', '娱乐', '住房', '通讯', '医疗', '教育', '其他']

const categoryIcons = {
    '餐饮': '🍔',
    '交通': '🚗',
    '购物': '🛍️',
    '娱乐': '🎮',
    '住房': '🏠',
    '通讯': '📱',
    '医疗': '💊',
    '教育': '📚',
    '其他': '📦'
}

const getCategoryIcon = (category) => {
    return categoryIcons[category] || '📦'
}

const showDetail = (expense) => {
    currentExpense.value = expense
    showDetailDialog.value = true
}

const rules = {
    amount: [{ required: true, message: '请输入金额', trigger: 'blur' }],
    category: [{ required: true, message: '请选择分类', trigger: 'change' }],
    expenseDate: [{ required: true, message: '请选择日期', trigger: 'change' }]
}

const formatDate = (dateStr) => {
    if (!dateStr) return ''
    return dateStr.substring(0, 10)
}

const loadData = async () => {
    try {
        const now = new Date()
        const [expenseRes, statsRes] = await Promise.all([
            getExpenses(1, 50),
            getStatistics(now.getFullYear(), now.getMonth() + 1)
        ])
        expenses.value = expenseRes.data.expenses || []
        stats.value = statsRes.data
    } catch (e) {
        console.error(e)
    }
}

const handleSubmit = async () => {
    await formRef.value.validate()
    loading.value = true
    try {
        await createExpense(form.value)
        ElMessage.success('记录成功')
        showDialog.value = false
        form.value = { amount: 0, category: '', expenseDate: new Date().toISOString().substring(0, 10), description: '', photoIds: [] }
        fileList.value = []
        loadData()
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}

const handleDelete = async (expense) => {
    await ElMessageBox.confirm('确定删除这条记录吗？', '提示', { type: 'warning' })
    try {
        await deleteExpense(expense.expenseId)
        ElMessage.success('已删除')
        loadData()
    } catch (e) {
        console.error(e)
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

onMounted(loadData)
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

.stats-section {
    padding: 28px;
    margin-bottom: 24px;
}

.stats-section h3 {
    margin-bottom: 20px;
    font-size: 20px;
}

.stats-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
    text-align: center;
}

.stat-label {
    display: block;
    color: #909399;
    font-size: 16px;
    margin-bottom: 12px;
}

.stat-value {
    font-size: 28px;
    font-weight: bold;
}

.stat-value.expense {
    color: #F56C6C;
}

.stat-value.income {
    color: #67C23A;
}

.expense-card {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px 24px;
    margin-bottom: 16px;
    cursor: pointer;
    transition: all 0.3s ease;
}

.expense-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
}

.expense-category {
    font-weight: 500;
    margin-right: 16px;
    font-size: 16px;
}

.expense-desc {
    color: #909399;
    font-size: 14px;
}

.expense-photos {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin-top: 12px;
}

.expense-photo {
    width: 60px;
    height: 60px;
    border-radius: 8px;
}

.expense-right {
    text-align: right;
}

.expense-amount {
    display: block;
    font-weight: bold;
    font-size: 20px;
}

.expense-amount.expense {
    color: #F56C6C;
}

.expense-amount.income {
    color: #67C23A;
}

.expense-amount-row {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    gap: 12px;
}

.expense-date {
    color: #909399;
    font-size: 14px;
}

.empty-tip {
    text-align: center;
    padding: 60px;
    color: #909399;
    font-size: 16px;
}

/* 详情弹窗样式 */
.detail-content {
    padding: 10px 0;
}

.detail-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 24px;
    padding-bottom: 20px;
    border-bottom: 1px solid #EBEEF5;
}

.detail-category {
    display: flex;
    align-items: center;
    gap: 12px;
}

.category-icon {
    font-size: 36px;
}

.category-name {
    font-size: 20px;
    font-weight: 600;
    color: #303133;
}

.detail-amount {
    font-size: 32px;
    font-weight: 700;
    color: #F56C6C;
}

.detail-info {
    margin-bottom: 24px;
}

.info-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 0;
    border-bottom: 1px solid #F2F6FC;
}

.info-item:last-child {
    border-bottom: none;
}

.info-label {
    color: #909399;
    font-size: 15px;
}

.info-value {
    color: #303133;
    font-size: 15px;
    font-weight: 500;
}

.detail-photos h4 {
    font-size: 16px;
    color: #303133;
    margin-bottom: 16px;
}

.photos-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
}

.detail-photo {
    width: 100%;
    height: 120px;
    border-radius: 12px;
}

.photo-more {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 60px;
    height: 60px;
    background: #F2F6FC;
    border-radius: 8px;
    color: #909399;
    font-size: 14px;
}
</style>

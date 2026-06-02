import request from './request'

export const createExpense = (data) => request.post('/expense', data)
export const getExpenses = (page, pageSize) => request.get('/expense/list', { params: { page, pageSize } })
export const getStatistics = (year, month) => request.get('/expense/statistics', { params: { year, month } })
export const deleteExpense = (id) => request.delete(`/expense/${id}`)

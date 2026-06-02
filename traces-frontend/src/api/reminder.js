import request from './request'

export const createReminder = (data) => request.post('/reminder', data)
export const getReminders = () => request.get('/reminder/list')
export const getUpcomingReminders = (days) => request.get('/reminder/upcoming', { params: { days } })
export const updateReminder = (id, data) => request.put(`/reminder/${id}`, data)
export const deleteReminder = (id) => request.delete(`/reminder/${id}`)

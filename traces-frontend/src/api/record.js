import request from './request'

export const createRecord = (data) => request.post('/record', data)
export const getRecords = (page, pageSize) => request.get('/record/list', { params: { page, pageSize } })
export const getRecord = (id) => request.get(`/record/${id}`)
export const updateRecord = (id, data) => request.put(`/record/${id}`, data)
export const deleteRecord = (id) => request.delete(`/record/${id}`)
export const likeRecord = (id) => request.post(`/record/${id}/like`)

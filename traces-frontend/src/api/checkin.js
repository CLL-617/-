import request from './request'

export const createCheckin = (data) => request.post('/checkin', data)
export const getCheckins = () => request.get('/checkin/list')
export const getMapData = () => request.get('/checkin/map')
export const deleteCheckin = (id) => request.delete(`/checkin/${id}`)
export const createFood = (data) => request.post('/food', data)
export const getFoods = (page, pageSize) => request.get('/food/list', { params: { page, pageSize } })

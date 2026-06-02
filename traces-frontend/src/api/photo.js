import request from './request'

export const uploadPhoto = (formData) => request.post('/photo/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
})
export const getPhotos = (page, pageSize) => request.get('/photo/list', { params: { page, pageSize } })
export const deletePhoto = (id) => request.delete(`/photo/${id}`)

package com.traces.service;

import com.traces.entity.Photo;
import com.traces.mapper.PhotoMapper;
import com.traces.util.FileUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;
import java.io.IOException;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
public class PhotoService {

    @Autowired
    private PhotoMapper photoMapper;

    @Autowired
    private FileUtil fileUtil;

    public Photo uploadPhoto(Long userId, Long recordId, MultipartFile file, String city, String tags) throws IOException {
        String filePath = fileUtil.upload(file, "photos");

        Photo photo = new Photo();
        photo.setUserId(userId);
        photo.setRecordId(recordId);
        photo.setFilePath(filePath);
        photo.setOriginalName(file.getOriginalFilename());
        photo.setFileSize(file.getSize());
        photo.setCity(city);
        photo.setTags(tags);
        photoMapper.insert(photo);

        return photo;
    }

    public Map<String, Object> getPhotos(Long userId, int page, int pageSize) {
        int offset = (page - 1) * pageSize;
        List<Photo> photos = photoMapper.findByUserId(userId, offset, pageSize);
        int total = photoMapper.countByUserId(userId);

        Map<String, Object> result = new HashMap<>();
        result.put("photos", photos);
        result.put("total", total);
        return result;
    }

    public void deletePhoto(Long photoId, Long userId) {
        Photo photo = photoMapper.findById(photoId);
        if (photo == null || !photo.getUserId().equals(userId)) {
            throw new RuntimeException("照片不存在或无权删除");
        }
        photoMapper.deleteById(photoId);
    }
}

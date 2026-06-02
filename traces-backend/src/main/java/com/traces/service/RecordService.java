package com.traces.service;

import com.traces.entity.Photo;
import com.traces.entity.Record;
import com.traces.mapper.PhotoMapper;
import com.traces.mapper.RecordMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
public class RecordService {

    @Autowired
    private RecordMapper recordMapper;

    @Autowired
    private PhotoMapper photoMapper;

    public Record createRecord(Record record) {
        recordMapper.insert(record);
        return record;
    }

    public Record getRecordById(Long recordId) {
        Record record = recordMapper.findById(recordId);
        if (record != null) {
            List<Photo> photos = photoMapper.findByRecordId(recordId);
            record.setPhotos(photos);
        }
        return record;
    }

    public Map<String, Object> getRecords(Long userId, int page, int pageSize) {
        int offset = (page - 1) * pageSize;
        List<Record> records = recordMapper.findByUserId(userId, offset, pageSize);
        int total = recordMapper.countByUserId(userId);

        for (Record record : records) {
            List<Photo> photos = photoMapper.findByRecordId(record.getRecordId());
            record.setPhotos(photos);
        }

        Map<String, Object> result = new HashMap<>();
        result.put("records", records);
        result.put("total", total);
        result.put("page", page);
        result.put("pageSize", pageSize);
        return result;
    }

    public void updateRecord(Long recordId, Long userId, Record updateData) {
        Record existing = recordMapper.findById(recordId);
        if (existing == null || !existing.getUserId().equals(userId)) {
            throw new RuntimeException("记录不存在或无权修改");
        }
        updateData.setRecordId(recordId);
        recordMapper.update(updateData);
    }

    public void deleteRecord(Long recordId, Long userId) {
        Record existing = recordMapper.findById(recordId);
        if (existing == null || !existing.getUserId().equals(userId)) {
            throw new RuntimeException("记录不存在或无权删除");
        }
        photoMapper.deleteByRecordId(recordId);
        recordMapper.deleteById(recordId);
    }

    public void likeRecord(Long recordId) {
        recordMapper.incrementLike(recordId);
    }
}

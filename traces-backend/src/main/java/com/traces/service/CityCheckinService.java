package com.traces.service;

import com.traces.entity.CityCheckin;
import com.traces.entity.FoodRecord;
import com.traces.mapper.CityCheckinMapper;
import com.traces.mapper.FoodRecordMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Map;

@Service
public class CityCheckinService {

    @Autowired
    private CityCheckinMapper checkinMapper;

    @Autowired
    private FoodRecordMapper foodMapper;

    public CityCheckin createCheckin(CityCheckin checkin) {
        checkinMapper.insert(checkin);
        return checkin;
    }

    public List<CityCheckin> getCheckins(Long userId) {
        return checkinMapper.findByUserId(userId);
    }

    public List<Map<String, Object>> getMapData(Long userId) {
        return checkinMapper.findMapData(userId);
    }

    public void deleteCheckin(Long checkinId, Long userId) {
        CityCheckin existing = checkinMapper.findById(checkinId);
        if (existing == null || !existing.getUserId().equals(userId)) {
            throw new RuntimeException("打卡记录不存在或无权删除");
        }
        checkinMapper.deleteById(checkinId);
    }

    public FoodRecord createFood(FoodRecord food) {
        foodMapper.insert(food);
        return food;
    }

    public List<FoodRecord> getFoods(Long userId, int page, int pageSize) {
        int offset = (page - 1) * pageSize;
        return foodMapper.findByUserId(userId, offset, pageSize);
    }

    public void deleteFood(Long foodId, Long userId) {
        FoodRecord existing = foodMapper.findById(foodId);
        if (existing == null || !existing.getUserId().equals(userId)) {
            throw new RuntimeException("美食记录不存在或无权删除");
        }
        foodMapper.deleteById(foodId);
    }
}

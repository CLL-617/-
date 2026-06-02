package com.traces.mapper;

import com.traces.entity.FoodRecord;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;
import java.util.List;

@Mapper
public interface FoodRecordMapper {
    int insert(FoodRecord food);
    List<FoodRecord> findByUserId(@Param("userId") Long userId, @Param("offset") int offset, @Param("limit") int limit);
    List<FoodRecord> findByCheckinId(@Param("checkinId") Long checkinId);
    FoodRecord findById(@Param("foodId") Long foodId);
    int deleteById(@Param("foodId") Long foodId);
}

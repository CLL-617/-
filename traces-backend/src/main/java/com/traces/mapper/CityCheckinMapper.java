package com.traces.mapper;

import com.traces.entity.CityCheckin;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;
import java.util.List;
import java.util.Map;

@Mapper
public interface CityCheckinMapper {
    int insert(CityCheckin checkin);
    List<CityCheckin> findByUserId(@Param("userId") Long userId);
    List<Map<String, Object>> findMapData(@Param("userId") Long userId);
    CityCheckin findById(@Param("checkinId") Long checkinId);
    int deleteById(@Param("checkinId") Long checkinId);
}

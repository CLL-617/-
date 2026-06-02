package com.traces.mapper;

import com.traces.entity.Record;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;
import java.util.List;

@Mapper
public interface RecordMapper {
    int insert(Record record);
    Record findById(@Param("recordId") Long recordId);
    List<Record> findByUserId(@Param("userId") Long userId, @Param("offset") int offset, @Param("limit") int limit);
    int countByUserId(@Param("userId") Long userId);
    int update(Record record);
    int deleteById(@Param("recordId") Long recordId);
    int incrementLike(@Param("recordId") Long recordId);
}

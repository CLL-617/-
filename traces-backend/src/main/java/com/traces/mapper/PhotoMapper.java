package com.traces.mapper;

import com.traces.entity.Photo;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;
import java.util.List;

@Mapper
public interface PhotoMapper {
    int insert(Photo photo);
    List<Photo> findByRecordId(@Param("recordId") Long recordId);
    int deleteByRecordId(@Param("recordId") Long recordId);
    List<Photo> findByUserId(@Param("userId") Long userId, @Param("offset") int offset, @Param("pageSize") int pageSize);
    Photo findById(@Param("photoId") Long photoId);
    int deleteById(@Param("photoId") Long photoId);
    int countByUserId(@Param("userId") Long userId);
}

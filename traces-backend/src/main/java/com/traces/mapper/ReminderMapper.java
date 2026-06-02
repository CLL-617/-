package com.traces.mapper;

import com.traces.entity.Reminder;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;
import java.util.List;

@Mapper
public interface ReminderMapper {
    int insert(Reminder reminder);
    List<Reminder> findByUserId(@Param("userId") Long userId);
    List<Reminder> findUpcoming(@Param("userId") Long userId, @Param("days") int days);
    Reminder findById(@Param("reminderId") Long reminderId);
    int update(Reminder reminder);
    int deleteById(@Param("reminderId") Long reminderId);
}

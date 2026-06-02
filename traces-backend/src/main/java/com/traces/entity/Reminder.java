package com.traces.entity;

import lombok.Data;
import java.time.LocalDate;
import java.time.LocalDateTime;

@Data
public class Reminder {
    private Long reminderId;
    private Long userId;
    private String title;
    private String reminderType; // birthday, anniversary, custom
    private LocalDate reminderDate;
    private Integer isRecurring;
    private String description;
    private Integer isNotified;
    private LocalDateTime createTime;
    private Integer daysUntil; // 距离提醒还有几天（计算字段）
}

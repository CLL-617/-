package com.traces.entity;

import lombok.Data;
import java.time.LocalDate;
import java.time.LocalDateTime;

@Data
public class FoodRecord {
    private Long foodId;
    private Long userId;
    private Long checkinId;
    private String foodName;
    private String restaurant;
    private String city;
    private Integer rating;
    private String photoIds;
    private String notes;
    private LocalDate recordDate;
    private LocalDateTime createTime;
}

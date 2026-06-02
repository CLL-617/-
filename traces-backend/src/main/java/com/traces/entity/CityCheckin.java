package com.traces.entity;

import lombok.Data;
import java.time.LocalDate;
import java.time.LocalDateTime;

@Data
public class CityCheckin {
    private Long checkinId;
    private Long userId;
    private String cityName;
    private String province;
    private LocalDate checkinDate;
    private String notes;
    private Integer rating;
    private LocalDateTime createTime;
}

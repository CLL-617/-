package com.traces.entity;

import lombok.Data;
import java.time.LocalDateTime;

@Data
public class Photo {
    private Long photoId;
    private Long userId;
    private Long recordId;
    private String filePath;
    private String originalName;
    private Long fileSize;
    private String city;
    private String tags;
    private LocalDateTime createTime;
}

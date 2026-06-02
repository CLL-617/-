package com.traces.entity;

import lombok.Data;
import java.time.LocalDateTime;

@Data
public class Photo {
    private Long photoId;
    private Long recordId;
    private String photoUrl;
    private Integer sortOrder;
    private LocalDateTime createTime;
}

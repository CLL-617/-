package com.traces.entity;

import lombok.Data;
import java.time.LocalDateTime;
import java.util.List;

@Data
public class Record {
    private Long recordId;
    private Long userId;
    private String content;
    private String mood;
    private String location;
    private Integer isPublic;
    private Integer likeCount;
    private LocalDateTime createTime;
    private LocalDateTime updateTime;
    private List<Photo> photos;
}

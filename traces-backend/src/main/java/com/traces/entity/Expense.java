package com.traces.entity;

import lombok.Data;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;

@Data
public class Expense {
    private Long expenseId;
    private Long userId;
    private BigDecimal amount;
    private String category; // 餐饮/交通/购物/娱乐/住房/其他
    private String description;
    private LocalDate expenseDate;
    private LocalDateTime createTime;
}

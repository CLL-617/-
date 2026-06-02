package com.traces.mapper;

import com.traces.entity.Expense;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;
import java.math.BigDecimal;
import java.util.List;
import java.util.Map;

@Mapper
public interface ExpenseMapper {
    int insert(Expense expense);
    List<Expense> findByUserId(@Param("userId") Long userId, @Param("offset") int offset, @Param("limit") int limit);
    Expense findById(@Param("expenseId") Long expenseId);
    int deleteById(@Param("expenseId") Long expenseId);
    int countByUserId(@Param("userId") Long userId);
    BigDecimal sumByMonth(@Param("userId") Long userId, @Param("year") int year, @Param("month") int month);
    List<Map<String, Object>> categoryStats(@Param("userId") Long userId, @Param("year") int year, @Param("month") int month);
}

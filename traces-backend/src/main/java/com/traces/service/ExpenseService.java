package com.traces.service;

import com.traces.entity.Expense;
import com.traces.mapper.ExpenseMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
public class ExpenseService {

    @Autowired
    private ExpenseMapper expenseMapper;

    public Expense createExpense(Expense expense) {
        expenseMapper.insert(expense);
        return expense;
    }

    public Map<String, Object> getExpenses(Long userId, int page, int pageSize) {
        int offset = (page - 1) * pageSize;
        List<Expense> expenses = expenseMapper.findByUserId(userId, offset, pageSize);
        int total = expenseMapper.countByUserId(userId);

        Map<String, Object> result = new HashMap<>();
        result.put("expenses", expenses);
        result.put("total", total);
        return result;
    }

    public void deleteExpense(Long expenseId, Long userId) {
        Expense existing = expenseMapper.findById(expenseId);
        if (existing == null || !existing.getUserId().equals(userId)) {
            throw new RuntimeException("记录不存在或无权删除");
        }
        expenseMapper.deleteById(expenseId);
    }

    public Map<String, Object> getStatistics(Long userId, Integer year, Integer month) {
        if (year == null) year = LocalDate.now().getYear();
        if (month == null) month = LocalDate.now().getMonthValue();

        BigDecimal totalAmount = expenseMapper.sumByMonth(userId, year, month);
        List<Map<String, Object>> categoryStats = expenseMapper.categoryStats(userId, year, month);

        Map<String, Object> result = new HashMap<>();
        result.put("year", year);
        result.put("month", month);
        result.put("totalAmount", totalAmount);
        result.put("categoryStats", categoryStats);
        return result;
    }
}

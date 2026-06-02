package com.traces.controller;

import com.traces.common.Result;
import com.traces.entity.Expense;
import com.traces.service.ExpenseService;
import com.traces.util.JwtUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import javax.servlet.http.HttpServletRequest;

@RestController
@RequestMapping("/api/expense")
public class ExpenseController {

    @Autowired
    private ExpenseService expenseService;

    @PostMapping
    public Result<?> createExpense(HttpServletRequest request, @RequestBody Expense expense) {
        try {
            Long userId = getUserId(request);
            expense.setUserId(userId);
            return Result.success(expenseService.createExpense(expense));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @GetMapping("/list")
    public Result<?> getExpenses(HttpServletRequest request,
                                 @RequestParam(defaultValue = "1") int page,
                                 @RequestParam(defaultValue = "20") int pageSize) {
        try {
            Long userId = getUserId(request);
            return Result.success(expenseService.getExpenses(userId, page, pageSize));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @GetMapping("/statistics")
    public Result<?> getStatistics(HttpServletRequest request,
                                   @RequestParam(required = false) Integer year,
                                   @RequestParam(required = false) Integer month) {
        try {
            Long userId = getUserId(request);
            return Result.success(expenseService.getStatistics(userId, year, month));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @DeleteMapping("/{id}")
    public Result<?> deleteExpense(HttpServletRequest request, @PathVariable Long id) {
        try {
            Long userId = getUserId(request);
            expenseService.deleteExpense(id, userId);
            return Result.success();
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    private Long getUserId(HttpServletRequest request) {
        String token = request.getHeader("Authorization");
        if (token != null && token.startsWith("Bearer ")) {
            token = token.substring(7);
        }
        return JwtUtil.getUserId(token);
    }
}

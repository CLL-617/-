package com.traces.controller;

import com.traces.common.Result;
import com.traces.entity.Reminder;
import com.traces.service.ReminderService;
import com.traces.util.JwtUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import javax.servlet.http.HttpServletRequest;

@RestController
@RequestMapping("/api/reminder")
public class ReminderController {

    @Autowired
    private ReminderService reminderService;

    @PostMapping
    public Result<?> createReminder(HttpServletRequest request, @RequestBody Reminder reminder) {
        try {
            Long userId = getUserId(request);
            reminder.setUserId(userId);
            return Result.success(reminderService.createReminder(reminder));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @GetMapping("/list")
    public Result<?> getReminders(HttpServletRequest request) {
        try {
            Long userId = getUserId(request);
            return Result.success(reminderService.getReminders(userId));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @GetMapping("/upcoming")
    public Result<?> getUpcomingReminders(HttpServletRequest request,
                                          @RequestParam(defaultValue = "7") int days) {
        try {
            Long userId = getUserId(request);
            return Result.success(reminderService.getUpcomingReminders(userId, days));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @PutMapping("/{id}")
    public Result<?> updateReminder(HttpServletRequest request, @PathVariable Long id, @RequestBody Reminder reminder) {
        try {
            Long userId = getUserId(request);
            reminderService.updateReminder(id, userId, reminder);
            return Result.success();
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @DeleteMapping("/{id}")
    public Result<?> deleteReminder(HttpServletRequest request, @PathVariable Long id) {
        try {
            Long userId = getUserId(request);
            reminderService.deleteReminder(id, userId);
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

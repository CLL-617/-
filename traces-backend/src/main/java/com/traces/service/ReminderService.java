package com.traces.service;

import com.traces.entity.Reminder;
import com.traces.mapper.ReminderMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class ReminderService {

    @Autowired
    private ReminderMapper reminderMapper;

    public Reminder createReminder(Reminder reminder) {
        reminderMapper.insert(reminder);
        return reminder;
    }

    public List<Reminder> getReminders(Long userId) {
        return reminderMapper.findByUserId(userId);
    }

    public List<Reminder> getUpcomingReminders(Long userId, int days) {
        return reminderMapper.findUpcoming(userId, days);
    }

    public void updateReminder(Long reminderId, Long userId, Reminder updateData) {
        Reminder existing = reminderMapper.findById(reminderId);
        if (existing == null || !existing.getUserId().equals(userId)) {
            throw new RuntimeException("提醒不存在或无权修改");
        }
        updateData.setReminderId(reminderId);
        reminderMapper.update(updateData);
    }

    public void deleteReminder(Long reminderId, Long userId) {
        Reminder existing = reminderMapper.findById(reminderId);
        if (existing == null || !existing.getUserId().equals(userId)) {
            throw new RuntimeException("提醒不存在或无权删除");
        }
        reminderMapper.deleteById(reminderId);
    }
}

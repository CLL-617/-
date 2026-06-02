package com.traces.controller;

import com.traces.common.Result;
import com.traces.entity.Record;
import com.traces.service.RecordService;
import com.traces.util.JwtUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import javax.servlet.http.HttpServletRequest;

@RestController
@RequestMapping("/api/record")
public class RecordController {

    @Autowired
    private RecordService recordService;

    @PostMapping
    public Result<?> createRecord(HttpServletRequest request, @RequestBody Record record) {
        try {
            Long userId = getUserId(request);
            record.setUserId(userId);
            Record created = recordService.createRecord(record);
            return Result.success(created);
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @GetMapping("/list")
    public Result<?> getRecords(HttpServletRequest request,
                                @RequestParam(defaultValue = "1") int page,
                                @RequestParam(defaultValue = "10") int pageSize) {
        try {
            Long userId = getUserId(request);
            return Result.success(recordService.getRecords(userId, page, pageSize));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @GetMapping("/{id}")
    public Result<?> getRecord(@PathVariable Long id) {
        try {
            Record record = recordService.getRecordById(id);
            if (record == null) {
                return Result.error("记录不存在");
            }
            return Result.success(record);
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @PutMapping("/{id}")
    public Result<?> updateRecord(HttpServletRequest request, @PathVariable Long id, @RequestBody Record record) {
        try {
            Long userId = getUserId(request);
            recordService.updateRecord(id, userId, record);
            return Result.success();
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @DeleteMapping("/{id}")
    public Result<?> deleteRecord(HttpServletRequest request, @PathVariable Long id) {
        try {
            Long userId = getUserId(request);
            recordService.deleteRecord(id, userId);
            return Result.success();
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @PostMapping("/{id}/like")
    public Result<?> likeRecord(@PathVariable Long id) {
        try {
            recordService.likeRecord(id);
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

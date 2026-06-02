package com.traces.controller;

import com.traces.common.Result;
import com.traces.entity.CityCheckin;
import com.traces.entity.FoodRecord;
import com.traces.service.CityCheckinService;
import com.traces.util.JwtUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import javax.servlet.http.HttpServletRequest;

@RestController
@RequestMapping("/api")
public class CityCheckinController {

    @Autowired
    private CityCheckinService checkinService;

    @PostMapping("/checkin")
    public Result<?> createCheckin(HttpServletRequest request, @RequestBody CityCheckin checkin) {
        try {
            Long userId = getUserId(request);
            checkin.setUserId(userId);
            return Result.success(checkinService.createCheckin(checkin));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @GetMapping("/checkin/list")
    public Result<?> getCheckins(HttpServletRequest request) {
        try {
            Long userId = getUserId(request);
            return Result.success(checkinService.getCheckins(userId));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @GetMapping("/checkin/map")
    public Result<?> getMapData(HttpServletRequest request) {
        try {
            Long userId = getUserId(request);
            return Result.success(checkinService.getMapData(userId));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @DeleteMapping("/checkin/{id}")
    public Result<?> deleteCheckin(HttpServletRequest request, @PathVariable Long id) {
        try {
            Long userId = getUserId(request);
            checkinService.deleteCheckin(id, userId);
            return Result.success();
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @PostMapping("/food")
    public Result<?> createFood(HttpServletRequest request, @RequestBody FoodRecord food) {
        try {
            Long userId = getUserId(request);
            food.setUserId(userId);
            return Result.success(checkinService.createFood(food));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @GetMapping("/food/list")
    public Result<?> getFoods(HttpServletRequest request,
                              @RequestParam(defaultValue = "1") int page,
                              @RequestParam(defaultValue = "20") int pageSize) {
        try {
            Long userId = getUserId(request);
            return Result.success(checkinService.getFoods(userId, page, pageSize));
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

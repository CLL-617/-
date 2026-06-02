package com.traces.controller;

import com.traces.common.Result;
import com.traces.entity.Photo;
import com.traces.service.PhotoService;
import com.traces.util.JwtUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import javax.servlet.http.HttpServletRequest;
import java.util.Map;

@RestController
@RequestMapping("/api/photo")
public class PhotoController {

    @Autowired
    private PhotoService photoService;

    @PostMapping("/upload")
    public Result<?> uploadPhoto(HttpServletRequest request,
                                 @RequestParam("file") MultipartFile file,
                                 @RequestParam(required = false) Long recordId,
                                 @RequestParam(required = false) String city,
                                 @RequestParam(required = false) String tags) {
        try {
            Long userId = getUserId(request);
            Photo photo = photoService.uploadPhoto(userId, recordId, file, city, tags);
            return Result.success(photo);
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @GetMapping("/list")
    public Result<?> getPhotos(HttpServletRequest request,
                               @RequestParam(defaultValue = "1") int page,
                               @RequestParam(defaultValue = "20") int pageSize) {
        try {
            Long userId = getUserId(request);
            return Result.success(photoService.getPhotos(userId, page, pageSize));
        } catch (Exception e) {
            return Result.error(e.getMessage());
        }
    }

    @DeleteMapping("/{id}")
    public Result<?> deletePhoto(HttpServletRequest request, @PathVariable Long id) {
        try {
            Long userId = getUserId(request);
            photoService.deletePhoto(id, userId);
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

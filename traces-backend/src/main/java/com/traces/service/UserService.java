package com.traces.service;

import com.traces.entity.User;
import com.traces.mapper.UserMapper;
import com.traces.util.JwtUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.HashMap;
import java.util.Map;

@Service
public class UserService {

    @Autowired
    private UserMapper userMapper;

    public Map<String, Object> register(String username, String password, String nickname) {
        User existing = userMapper.findByUsername(username);
        if (existing != null) {
            throw new RuntimeException("用户名已存在");
        }

        User user = new User();
        user.setUsername(username);
        user.setPassword(password);
        user.setNickname(nickname != null ? nickname : username);
        userMapper.insert(user);

        String token = JwtUtil.generateToken(user.getUserId(), username);
        Map<String, Object> result = new HashMap<>();
        result.put("token", token);
        result.put("user", user);
        return result;
    }

    public Map<String, Object> login(String username, String password) {
        User user = userMapper.findByUsername(username);
        if (user == null || !user.getPassword().equals(password)) {
            throw new RuntimeException("用户名或密码错误");
        }

        String token = JwtUtil.generateToken(user.getUserId(), username);
        Map<String, Object> result = new HashMap<>();
        result.put("token", token);
        result.put("user", user);
        return result;
    }

    public User getUserById(Long userId) {
        return userMapper.findById(userId);
    }

    public void updateProfile(Long userId, User updateData) {
        updateData.setUserId(userId);
        userMapper.update(updateData);
    }
}

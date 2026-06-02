package com.traces;

import org.mybatis.spring.annotation.MapperScan;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
@MapperScan("com.traces.mapper")
public class TracesApplication {
    public static void main(String[] args) {
        SpringApplication.run(TracesApplication.class, args);
    }
}

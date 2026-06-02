package com.traces.util;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;
import org.springframework.web.multipart.MultipartFile;
import java.io.File;
import java.io.IOException;
import java.util.UUID;

@Component
public class FileUtil {

    @Value("${file.upload-path}")
    private String uploadPath;

    public String upload(MultipartFile file, String subDir) throws IOException {
        String dir = uploadPath + subDir;
        File dirFile = new File(dir);
        if (!dirFile.exists()) {
            dirFile.mkdirs();
        }

        String originalName = file.getOriginalFilename();
        String ext = originalName.substring(originalName.lastIndexOf("."));
        String fileName = UUID.randomUUID().toString() + ext;

        String filePath = dir + "/" + fileName;
        file.transferTo(new File(filePath));

        return subDir + "/" + fileName;
    }
}
